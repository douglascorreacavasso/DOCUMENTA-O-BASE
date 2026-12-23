package br.com.ponte.arquivos;

import android.app.*;
import android.content.*;
import android.content.res.ColorStateList;
import android.database.Cursor;
import android.graphics.drawable.GradientDrawable;
import android.net.*;
import android.os.*;
import android.provider.DocumentsContract;
import android.provider.OpenableColumns;
import android.text.*;
import android.view.*;
import android.widget.*;
import br.com.ponte.arquivos.Fila.Job;
import com.google.zxing.integration.android.IntentIntegrator;
import com.google.zxing.integration.android.IntentResult;
import java.io.*;
import java.security.MessageDigest;
import java.util.*;
import java.util.concurrent.*;
import org.json.JSONObject;

/** Botões e progresso fixos em cima; só a lista rola, embaixo. */
public final class MainActivity extends Activity {
  private static final int PICK = 11, TREE = 12;
  private static final int BG = 0xff10243a, PANEL = 0xff1b3550, TEXT = 0xffe7f3ff, MUTED = 0xffa5bfd4, CYAN = 0xff26d7d9, RED = 0xffff9a8a, GREEN = 0xff5fe08a;

  static final class Item {
    final Uri uri; final String name, docId; final boolean folder;
    Item(Uri u, String n, String d, boolean f) { uri = u; name = n == null ? "arquivo" : n; docId = d; folder = f; }
  }

  private final ExecutorService io = Executors.newSingleThreadExecutor();
  private final Handler ui = new Handler(Looper.getMainLooper());
  private final LinkedHashMap<Uri, Item> selected = new LinkedHashMap<>();
  private final ArrayList<Item> visible = new ArrayList<>();
  private final ArrayList<Job> jobs = new ArrayList<>();
  private final ArrayDeque<String> folders = new ArrayDeque<>();
  private Fila store;
  private Uri treeUri;
  private PinnedClient client;
  private volatile boolean cancelled, busy, persistOk = true;
  private boolean showingQueue;

  // Andamento do envio: escrito pela tarefa, lido pela tela a cada 200 ms.
  private volatile int total, finished, failed;
  private volatile long fileDone, fileSize;
  private volatile String current = "", phase = "";
  private volatile boolean sending;
  private long startedAt;

  private volatile boolean pinging; private boolean front, reachable; private Boolean pcInternet;
  private TextView signals, status, progressTitle, progressFile, listTitle;
  private ProgressBar totalBar, fileBar;
  private LinearLayout progressCard, pickRow, actionRow;
  private Button scan, copy, move, markAll, back, toggleList, cancel;
  private EditText search;
  private final Rows rows = new Rows();

  @Override public void onCreate(Bundle b) {
    super.onCreate(b);
    getWindow().setStatusBarColor(BG); getWindow().setNavigationBarColor(BG);
    getWindow().setSoftInputMode(WindowManager.LayoutParams.SOFT_INPUT_ADJUST_RESIZE | WindowManager.LayoutParams.SOFT_INPUT_STATE_HIDDEN);
    int p = dp(12);
    LinearLayout root = new LinearLayout(this); root.setOrientation(LinearLayout.VERTICAL); root.setBackgroundColor(BG); root.setPadding(p, p, p, 0);
    root.setOnApplyWindowInsetsListener((v, i) -> { v.setPadding(p, p + i.getSystemWindowInsetTop(), p, i.getSystemWindowInsetBottom()); return i; });

    LinearLayout head = row();
    TextView title = label("PONTE ARQUIVOS", 20); title.setTextColor(CYAN); title.setTypeface(null, android.graphics.Typeface.BOLD);
    head.addView(title, weight());
    Button more = button("Mais ▾", null); more.setOnClickListener(this::menu); head.addView(more);
    root.addView(head);

    signals = label("", 14); root.addView(signals);
    status = label("Abra o PONTE Arquivos no computador e leia o QR Code.", 14); root.addView(status);
    scan = button("Ler QR Code do PC", v -> scan()); strong(scan); root.addView(scan, wide());

    progressCard = new LinearLayout(this); progressCard.setOrientation(LinearLayout.VERTICAL); progressCard.setPadding(p, dp(8), p, dp(8));
    GradientDrawable card = new GradientDrawable(); card.setColor(PANEL); card.setCornerRadius(dp(10)); progressCard.setBackground(card);
    progressTitle = label("", 17); progressTitle.setTypeface(null, android.graphics.Typeface.BOLD); progressCard.addView(progressTitle);
    totalBar = bar(12); progressCard.addView(totalBar);
    progressFile = label("", 13); progressFile.setSingleLine(true); progressFile.setEllipsize(TextUtils.TruncateAt.MIDDLE); progressCard.addView(progressFile);
    fileBar = bar(5); progressCard.addView(fileBar);
    cancel = button("Cancelar envio", v -> cancelSend()); progressCard.addView(cancel, wide());
    progressCard.setVisibility(View.GONE); root.addView(progressCard, wide());

    LinearLayout pick = pickRow = row();
    pick.addView(button("Escolher arquivos", v -> pick(false)), weight()); pick.addView(button("Escolher pasta", v -> pick(true)), weight()); root.addView(pick);
    LinearLayout actions = actionRow = row();
    copy = button("Copiar para PC", v -> enqueue(false)); strong(copy); move = button("Mover para PC", v -> enqueue(true));
    actions.addView(copy, weight()); actions.addView(move, weight()); root.addView(actions);

    LinearLayout filter = row(); filter.setGravity(Gravity.CENTER_VERTICAL);
    search = edit("Buscar na lista", InputType.TYPE_CLASS_TEXT); filter.addView(search, weight());
    markAll = button("Marcar todos", v -> markAll()); filter.addView(markAll); root.addView(filter);
    search.addTextChangedListener(new TextWatcher() {
      public void beforeTextChanged(CharSequence s, int a, int c, int d) {}
      public void onTextChanged(CharSequence s, int a, int c, int d) { rows.reload(); }
      public void afterTextChanged(Editable e) {}
    });

    LinearLayout listHead = row(); listHead.setGravity(Gravity.CENTER_VERTICAL);
    back = button("◀ Voltar", v -> { if (!busy && folders.size() > 1) { folders.pop(); loadFolder(); } }); listHead.addView(back);
    listTitle = label("", 14); listHead.addView(listTitle, weight());
    toggleList = button("", v -> { showingQueue = !showingQueue; rows.reload(); }); listHead.addView(toggleList); root.addView(listHead);

    ListView list = new ListView(this); list.setAdapter(rows); list.setFastScrollEnabled(true); list.setDivider(null);
    list.setOnItemClickListener((a, v, i, id) -> rows.click(i));
    root.addView(list, new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, 0, 1));
    setContentView(root);

    store = new Fila(this); jobs.addAll(store.load()); showingQueue = !jobs.isEmpty(); rows.reload();
    if (b == null) openLink(getIntent());
  }

  // ---------- Aparência ----------
  private int dp(int v) { return Math.round(v * getResources().getDisplayMetrics().density); }
  private LinearLayout row() { LinearLayout l = new LinearLayout(this); l.setOrientation(LinearLayout.HORIZONTAL); return l; }
  private LinearLayout.LayoutParams weight() { return new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1); }
  private LinearLayout.LayoutParams wide() { return new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT); }
  private TextView label(String s, int sp) { TextView t = new TextView(this); t.setText(s); t.setTextSize(sp); t.setTextColor(TEXT); t.setPadding(0, dp(4), 0, dp(4)); return t; }
  private EditText edit(String hint, int type) { EditText e = new EditText(this); e.setHint(hint); e.setTextColor(TEXT); e.setHintTextColor(MUTED); e.setInputType(type); e.setSingleLine(true); return e; }
  private Button button(String s, View.OnClickListener c) { Button b = new Button(this); b.setText(s); b.setAllCaps(false); b.setTextColor(TEXT); b.setBackgroundTintList(ColorStateList.valueOf(0xff28506f)); b.setOnClickListener(c); return b; }
  private void strong(Button b) {
    int[][] states = {{-android.R.attr.state_enabled}, {}};
    b.setBackgroundTintList(new ColorStateList(states, new int[]{PANEL, CYAN})); b.setTextColor(new ColorStateList(states, new int[]{MUTED, BG}));
    b.setTextSize(16); b.setTypeface(null, android.graphics.Typeface.BOLD);
  }
  private ProgressBar bar(int height) {
    ProgressBar b = new ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal); b.setMax(1000);
    b.setProgressTintList(ColorStateList.valueOf(CYAN)); b.setIndeterminateTintList(ColorStateList.valueOf(CYAN)); b.setProgressBackgroundTintList(ColorStateList.valueOf(MUTED));
    b.setLayoutParams(new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, dp(height))); b.setScaleY(height > 8 ? 2f : 1f); return b;
  }
  private void say(String s) { ui.post(() -> status.setText(s)); }

  private void menu(View anchor) {
    PopupMenu m = new PopupMenu(this, anchor);
    m.getMenu().add("Ler QR Code de outro PC").setOnMenuItemClickListener(i -> { scan(); return true; });
    m.getMenu().add("Repetir os que faltaram").setOnMenuItemClickListener(i -> { retry(); return true; });
    m.getMenu().add("Limpar lista").setOnMenuItemClickListener(i -> { clear(); return true; });
    m.getMenu().add("Reassociar pendentes após reinício do PC").setOnMenuItemClickListener(i -> { rebindPending(); return true; });
    m.getMenu().add("Digitar os dados em vez de ler").setOnMenuItemClickListener(i -> { typeData(); return true; });
    m.show();
  }

  /** Lista única: arquivos para escolher ou fila de envio. Só desenha as linhas que aparecem na tela. */
  private final class Rows extends BaseAdapter {
    private final ArrayList<Object> shown = new ArrayList<>();
    void reload() {
      shown.clear(); String q = search.getText().toString().trim().toLowerCase(Locale.ROOT);
      for (Object o : showingQueue ? jobs : visible) if (q.isEmpty() || nameOf(o).toLowerCase(Locale.ROOT).contains(q)) shown.add(o);
      notifyDataSetChanged(); buttons();
    }
    String nameOf(Object o) { return o instanceof Job ? ((Job) o).name : ((Item) o).name; }
    @Override public int getCount() { return shown.size(); }
    @Override public Object getItem(int i) { return shown.get(i); }
    @Override public long getItemId(int i) { return i; }
    @Override public View getView(int i, View old, ViewGroup parent) {
      TextView t = old != null ? (TextView) old : label("", 15);
      if (old == null) { t.setPadding(dp(4), dp(10), dp(4), dp(10)); t.setMaxLines(2); t.setEllipsize(TextUtils.TruncateAt.MIDDLE); }
      Object o = shown.get(i); t.setTextColor(TEXT);
      if (o instanceof Job) {
        Job j = (Job) o; boolean bad = !j.done() && (j.state.startsWith("Falhou") || j.state.startsWith("Já existe") || j.state.startsWith("Recibo") || j.state.startsWith("Origem") || j.state.startsWith("Recebido"));
        t.setText((j.done() ? "✓  " : bad ? "✕  " : "…  ") + j.name + "\n      " + j.state); t.setTextColor(j.done() ? CYAN : bad ? RED : TEXT);
      } else { Item x = (Item) o; t.setText(x.folder ? "📁  " + x.name : (selected.containsKey(x.uri) ? "☑  " : "☐  ") + x.name); }
      return t;
    }
    void click(int i) {
      Object o = shown.get(i); if (busy || !(o instanceof Item)) return; Item x = (Item) o;
      if (x.folder) { folders.push(x.docId); loadFolder(); return; }
      if (selected.remove(x.uri) == null) selected.put(x.uri, x);
      notifyDataSetChanged(); buttons();
    }
    ArrayList<Item> files() { ArrayList<Item> f = new ArrayList<>(); for (Object o : shown) if (o instanceof Item && !((Item) o).folder) f.add((Item) o); return f; }
  }

  private void buttons() {
    int n = selected.size(); boolean linked = client != null && client.token != null;
    copy.setText(n == 0 ? "Copiar para PC" : "Copiar para PC (" + n + ")"); move.setText(n == 0 ? "Mover para PC" : "Mover para PC (" + n + ")");
    copy.setEnabled(!busy); move.setEnabled(!busy); scan.setEnabled(!busy);
    scan.setVisibility(sending || linked ? View.GONE : View.VISIBLE); pickRow.setVisibility(sending ? View.GONE : View.VISIBLE); actionRow.setVisibility(sending ? View.GONE : View.VISIBLE);
    back.setVisibility(!showingQueue && folders.size() > 1 ? View.VISIBLE : View.GONE);
    markAll.setVisibility(showingQueue ? View.GONE : View.VISIBLE); markAll.setEnabled(!busy);
    ArrayList<Item> files = showingQueue ? new ArrayList<>() : rows.files(); boolean all = !files.isEmpty(); for (Item x : files) if (!selected.containsKey(x.uri)) { all = false; break; }
    markAll.setText(all ? "Desmarcar" : "Marcar todos");
    listTitle.setText(showingQueue ? "Envio: " + jobs.size() + " arquivo(s)" : visible.isEmpty() ? "Nenhum arquivo escolhido" : n + " de " + files.size() + " marcado(s)");
    toggleList.setVisibility(jobs.isEmpty() && !showingQueue ? View.GONE : View.VISIBLE); toggleList.setText(showingQueue ? "Ver arquivos" : "Ver envio");
  }

  private void markAll() {
    if (busy) return; ArrayList<Item> files = rows.files(); boolean all = true; for (Item x : files) if (!selected.containsKey(x.uri)) { all = false; break; }
    for (Item x : files) if (all) selected.remove(x.uri); else selected.put(x.uri, x);
    rows.notifyDataSetChanged(); buttons();
  }

  // ---------- Vincular ao PC ----------
  @Override protected void onNewIntent(Intent i) { super.onNewIntent(i); setIntent(i); openLink(i); }

  /** QR Code lido pela câmera do próprio celular: o Android abre o aplicativo com o endereço ponte://. */
  private void openLink(Intent i) {
    if (i == null || !Intent.ACTION_VIEW.equals(i.getAction()) || i.getData() == null || (i.getFlags() & Intent.FLAG_ACTIVITY_LAUNCHED_FROM_HISTORY) != 0) return;
    String text = i.getDataString(); i.setData(null);
    // Link vindo de fora não troca um PC já vinculado sem confirmação.
    if (client != null && client.token != null) new AlertDialog.Builder(this).setTitle("Trocar de computador?").setMessage("Este celular já está vinculado. Vincular ao computador do QR Code?").setNegativeButton("Não", null).setPositiveButton("Vincular", (d, w) -> linkPc(text)).show();
    else linkPc(text);
  }
  private void scan() {
    if (busy) return;
    new IntentIntegrator(this).setCaptureActivity(LeitorActivity.class).setDesiredBarcodeFormats(IntentIntegrator.QR_CODE).setPrompt("Aponte para o QR Code na tela do computador").setBeepEnabled(false).setOrientationLocked(true).initiateScan();
  }
  private void linkPc(String text) {
    if (busy) { say("Aguarde terminar o envio e leia de novo."); return; }
    try { Protocol.Link l = Protocol.link(text); connect(l.ip, l.port, l.pin, l.code); } catch (IllegalArgumentException e) { say(e.getMessage()); }
  }
  private void typeData() {
    if (busy) return; LinearLayout form = new LinearLayout(this); form.setOrientation(LinearLayout.VERTICAL); form.setPadding(dp(20), 0, dp(20), 0);
    EditText ip = edit("IPv4 do computador", InputType.TYPE_CLASS_TEXT), port = edit("Porta", InputType.TYPE_CLASS_NUMBER), pin = edit("Fingerprint (64 caracteres)", InputType.TYPE_CLASS_TEXT), code = edit("Código de 8 dígitos", InputType.TYPE_CLASS_NUMBER);
    form.addView(ip); form.addView(port); form.addView(pin); form.addView(code);
    new AlertDialog.Builder(this).setTitle("Dados mostrados no PC").setView(form).setNegativeButton("Cancelar", null).setPositiveButton("Vincular", (d, w) ->
      connect(ip.getText().toString().trim(), port.getText().toString().trim(), pin.getText().toString().trim().toLowerCase(Locale.ROOT), code.getText().toString().trim())).show();
  }
  private void connect(String ip, String port, String pin, String code) {
    if (busy) return; busy = true; cancelled = false; if (client != null) { client.cancel(); client = null; }
    say("Vinculando ao PC…"); buttons();
    io.execute(() -> {
      PinnedClient ok = null; String text;
      try { PinnedClient next = new PinnedClient(Protocol.endpoint(ip, port), pin); next.pair(code); ok = next; text = "Vinculado ao PC " + ip + ". Escolha os arquivos."; }
      catch (java.net.ConnectException | java.net.SocketTimeoutException | java.net.NoRouteToHostException e) { text = "O celular não alcançou o PC. Confira se os dois estão no mesmo Wi-Fi e se o Windows liberou o PONTE Arquivos na rede."; }
      catch (Exception e) { text = "Não vinculou. Leia de novo o QR Code que está na tela do PC."; }
      final PinnedClient linked = ok; final String message = text;
      ui.post(() -> { client = linked; busy = false; reachable = linked != null; pcInternet = null; status.setText(message); buttons(); beat(); });
    });
  }

  // ---------- Sinais: PC ligado, internet do PC e do celular ----------
  @Override protected void onStart() { super.onStart(); front = true; ui.removeCallbacks(heartbeat); heartbeat.run(); }
  @Override protected void onStop() { front = false; ui.removeCallbacks(heartbeat); super.onStop(); }
  private final Runnable heartbeat = new Runnable() { @Override public void run() { if (!front) return; beat(); ui.postDelayed(this, 5000); } };
  private boolean internet() {
    ConnectivityManager m = getSystemService(ConnectivityManager.class); if (m == null) return false; NetworkCapabilities n = m.getNetworkCapabilities(m.getActiveNetwork());
    return n != null && n.hasCapability(NetworkCapabilities.NET_CAPABILITY_VALIDATED);
  }
  private void beat() {
    final boolean net = internet(); signals(net); final PinnedClient c = client; if (c == null || c.token == null || busy || pinging) return;
    pinging = true;
    io.execute(() -> {
      Boolean pc = null; boolean ok = false, ended = false;
      try { pc = c.ping(net); ok = true; } catch (javax.net.ssl.SSLHandshakeException e) { ended = true; } catch (Exception e) { ended = "HTTP 401".equals(e.getMessage()); }
      final Boolean pcNet = pc; final boolean alive = ok, over = ended;
      ui.post(() -> { pinging = false; if (client != c) return; reachable = alive; pcInternet = pcNet; if (over && !busy) { client = null; status.setText("O PC encerrou o vínculo. Leia de novo o QR Code que está na tela dele."); buttons(); } signals(net); });
    });
  }
  private void signals(boolean net) {
    boolean linked = client != null && client.token != null, on = linked && (reachable || sending); SpannableStringBuilder s = new SpannableStringBuilder();
    signal(s, on ? 1 : linked ? 0 : -1, on ? "PC conectado" : linked ? "PC desligado ou fora da rede" : "PC não vinculado");
    if (on && pcInternet != null) signal(s, pcInternet ? 1 : 0, pcInternet ? "PC com internet" : "PC sem internet");
    signal(s, net ? 1 : 0, net ? "Celular com internet" : "Celular sem internet"); signals.setText(s);
  }
  private void signal(SpannableStringBuilder s, int state, String text) {
    if (s.length() > 0) s.append("\n"); int a = s.length(); s.append(state > 0 ? "✔ " : state == 0 ? "✕ " : "○ ").append(text);
    s.setSpan(new android.text.style.ForegroundColorSpan(state > 0 ? GREEN : state == 0 ? RED : MUTED), a, s.length(), Spanned.SPAN_EXCLUSIVE_EXCLUSIVE);
  }

  // ---------- Escolher arquivos ----------
  private void pick(boolean tree) {
    if (busy) return; Intent i = new Intent(tree ? Intent.ACTION_OPEN_DOCUMENT_TREE : Intent.ACTION_OPEN_DOCUMENT);
    if (!tree) { i.setType("*/*"); i.addCategory(Intent.CATEGORY_OPENABLE); i.putExtra(Intent.EXTRA_ALLOW_MULTIPLE, true); }
    i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION | Intent.FLAG_GRANT_WRITE_URI_PERMISSION | Intent.FLAG_GRANT_PERSISTABLE_URI_PERMISSION); startActivityForResult(i, tree ? TREE : PICK);
  }
  @Override protected void onActivityResult(int req, int result, Intent data) {
    super.onActivityResult(req, result, data);
    IntentResult qr = IntentIntegrator.parseActivityResult(req, result, data);
    if (qr != null) { if (qr.getContents() != null) linkPc(qr.getContents()); return; }
    if (result != RESULT_OK || data == null || busy) return;
    int flags = data.getFlags() & (Intent.FLAG_GRANT_READ_URI_PERMISSION | Intent.FLAG_GRANT_WRITE_URI_PERMISSION);
    if (req == TREE && data.getData() != null) {
      treeUri = data.getData(); grant(treeUri, flags); selected.clear(); folders.clear(); folders.push(DocumentsContract.getTreeDocumentId(treeUri)); loadFolder();
    } else if (req == PICK) {
      treeUri = null; folders.clear(); LinkedHashSet<Uri> uris = new LinkedHashSet<>(); ClipData clip = data.getClipData();
      if (clip != null) for (int i = 0; i < clip.getItemCount(); i++) uris.add(clip.getItemAt(i).getUri()); else uris.add(data.getData());
      list(true, () -> { ArrayList<Item> out = new ArrayList<>(); for (Uri u : uris) if (u != null && "content".equals(u.getScheme())) { grant(u, flags); out.add(new Item(u, nameOf(u), null, false)); } return out; });
    }
  }
  private void grant(Uri u, int flags) { try { getContentResolver().takePersistableUriPermission(u, flags); } catch (SecurityException ignored) { /* permissão só desta vez; repetir pode exigir nova escolha */ } }
  private String nameOf(Uri u) { try (Cursor c = getContentResolver().query(u, new String[]{OpenableColumns.DISPLAY_NAME}, null, null, null)) { if (c != null && c.moveToFirst() && !c.isNull(0)) return c.getString(0); } catch (Exception ignored) {} return "arquivo"; }

  private void loadFolder() {
    if (treeUri == null || folders.isEmpty()) return; final Uri tree = treeUri; final String folder = folders.peek();
    list(false, () -> {
      ArrayList<Item> dirs = new ArrayList<>(), files = new ArrayList<>();
      String[] cols = {DocumentsContract.Document.COLUMN_DOCUMENT_ID, DocumentsContract.Document.COLUMN_DISPLAY_NAME, DocumentsContract.Document.COLUMN_MIME_TYPE, DocumentsContract.Document.COLUMN_FLAGS};
      try (Cursor c = getContentResolver().query(DocumentsContract.buildChildDocumentsUriUsingTree(tree, folder), cols, null, null, null)) {
        if (c == null) throw new IOException("pasta");
        while (c.moveToNext()) {
          boolean dir = DocumentsContract.Document.MIME_TYPE_DIR.equals(c.getString(2)); if (!dir && (c.getInt(3) & DocumentsContract.Document.FLAG_VIRTUAL_DOCUMENT) != 0) continue;
          (dir ? dirs : files).add(new Item(DocumentsContract.buildDocumentUriUsingTree(tree, c.getString(0)), c.getString(1), c.getString(0), dir));
        }
      }
      Comparator<Item> byName = (a, b) -> a.name.compareToIgnoreCase(b.name); dirs.sort(byName); files.sort(byName); dirs.addAll(files); return dirs;
    });
  }

  /** Monta a lista fora da tela, para não travar com milhares de arquivos. */
  private void list(boolean select, Callable<ArrayList<Item>> read) {
    busy = true; showingQueue = false; visible.clear(); search.setText(""); rows.reload(); listTitle.setText("Carregando a lista…");
    io.execute(() -> {
      ArrayList<Item> got = null; try { got = read.call(); } catch (Exception ignored) {} final ArrayList<Item> items = got;
      ui.post(() -> {
        busy = false; if (items == null) say("Não foi possível abrir esta pasta."); else visible.addAll(items);
        if (select) { selected.clear(); for (Item x : visible) selected.put(x.uri, x); } rows.reload();
      });
    });
  }

  // ---------- Fila ----------
  private void clear() {
    if (busy) return; ArrayList<Job> old = new ArrayList<>(); int left = 0; for (Job j : jobs) if (j.done()) old.add(j); else left++;
    final int pending = left;
    Runnable run = () -> { if (busy) return; ArrayList<Job> all = new ArrayList<>(jobs); if (!store.removeDone(all)) { say("Não foi possível limpar a lista."); return; } jobs.clear(); selected.clear(); visible.clear(); treeUri = null; folders.clear(); forgetGrants(); showingQueue = false; progressCard.setVisibility(View.GONE); rows.reload(); };
    if (pending == 0) run.run(); else new AlertDialog.Builder(this).setTitle("Limpar a lista?").setMessage(pending + " arquivo(s) ainda não foram enviados. Eles continuam no celular.").setNegativeButton("Cancelar", null).setPositiveButton("Limpar", (d, w) -> run.run()).show();
  }
  private void forgetGrants() { for (UriPermission p : getContentResolver().getPersistedUriPermissions()) try { getContentResolver().releasePersistableUriPermission(p.getUri(), (p.isReadPermission() ? Intent.FLAG_GRANT_READ_URI_PERMISSION : 0) | (p.isWritePermission() ? Intent.FLAG_GRANT_WRITE_URI_PERMISSION : 0)); } catch (Exception ignored) {} }

  private boolean ready() { if (busy) return false; if (client == null || client.token == null) { say("Primeiro leia o QR Code do PC."); scan(); return false; } return true; }

  private void enqueue(boolean move) {
    if (busy) return; if (selected.isEmpty()) { say("Marque os arquivos na lista."); return; } if (!ready()) return;
    Runnable run = () -> {
      if (busy) return; ArrayList<Job> done = new ArrayList<>(), added = new ArrayList<>(); int refused = 0; for (Job j : jobs) if (j.done()) done.add(j);
      for (Item x : selected.values()) { if (!Protocol.validName(x.name)) { refused++; continue; } Job j = new Job(UUID.randomUUID().toString(), x.uri, x.name, move); j.endpoint = client.endpoint; j.fingerprint = client.pin; added.add(j); }
      if (refused > 0) say(refused + " arquivo(s) ficaram de fora: o nome não é aceito pelo Windows.");
      store.removeDone(done); jobs.removeAll(new HashSet<>(done)); persistOk = store.save(added); if (!persistOk) { say("Não foi possível gravar a fila no celular; nada foi enviado."); rows.reload(); return; }
      jobs.addAll(added); selected.clear(); begin();
    };
    if (move) new AlertDialog.Builder(this).setTitle("Mover " + selected.size() + " arquivo(s)?").setMessage("Cada original só é apagado do celular depois que o PC confirma que recebeu o arquivo inteiro. Se algo falhar, o original fica.").setNegativeButton("Cancelar", null).setPositiveButton("Mover", (d, w) -> run.run()).show(); else run.run();
  }
  private void retry() { if (!ready()) return; for (Job j : jobs) if (!j.done()) { begin(); return; } say("Não há nada pendente."); }
  private void rebindPending() {
    if (!ready()) return; final PinnedClient c = client; final ArrayList<Job> match = new ArrayList<>();
    for (Job j : jobs) if (Protocol.rebindAllowed(true, j.done(), j.endpoint, c.endpoint, j.fingerprint, c.pin)) match.add(j);
    if (match.isEmpty()) { say("Não há pendentes deste mesmo PC."); return; }
    new AlertDialog.Builder(this).setTitle("Reassociar " + match.size() + " pendente(s)?").setMessage("Confirme que é o MESMO computador e a MESMA pasta de antes. Nada é enviado nem apagado agora; depois use Repetir os que faltaram.").setNegativeButton("Cancelar", null).setPositiveButton("É o mesmo", (d, w) -> {
      if (busy || client != c) return; for (Job j : match) { j.fingerprint = c.pin; j.state = "Reassociado; toque em Repetir"; }
      persistOk = store.save(match); say(persistOk ? "Reassociado. Agora use Repetir os que faltaram." : "Não foi possível gravar a fila; envio bloqueado."); rows.reload();
    }).show();
  }

  // ---------- Envio ----------
  private void begin() {
    if (busy) return; final PinnedClient c = client; final ArrayList<Job> todo = new ArrayList<>(), other = new ArrayList<>();
    for (Job j : jobs) if (!j.done()) { if (c.endpoint.equals(j.endpoint) && c.pin.equals(j.fingerprint)) { j.state = "Na fila"; todo.add(j); } else { j.state = "De outro vínculo: use Mais, Reassociar"; other.add(j); } }
    showingQueue = true; rows.reload(); if (todo.isEmpty()) { say("Os pendentes são de outro vínculo. Use Mais, Reassociar pendentes."); return; }
    cancelled = false; busy = true; sending = true; total = todo.size(); finished = 0; failed = 0; fileDone = 0; fileSize = 0; current = ""; phase = "Preparando"; startedAt = SystemClock.elapsedRealtime();
    getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); progressCard.setVisibility(View.VISIBLE); cancel.setVisibility(View.VISIBLE); cancel.setEnabled(true); buttons(); ui.removeCallbacks(ticker); ticker.run();
    io.execute(() -> {
      String stop = null; int unreachable = 0;
      try {
        for (Job j : todo) {
          if (cancelled) break; current = j.name; fileDone = 0; fileSize = 0;
          boolean reached = execute(j, c); if (j.done()) finished++; else if (!cancelled) failed++;
          unreachable = reached ? 0 : unreachable + 1;
          if (unreachable >= 3) { stop = "O PC parou de responder. Confira o programa no PC e o Wi-Fi, e leia o QR Code de novo."; break; }
        }
      } finally { final String why = stop; ui.post(() -> end(why)); }
    });
  }
  private final Runnable ticker = new Runnable() { @Override public void run() { if (!sending) return; showProgress(); rows.notifyDataSetChanged(); ui.postDelayed(this, 200); } };

  private void showProgress() {
    int n = finished + failed, t = Math.max(1, total); double part = fileSize > 0 ? Math.min(1d, (double) fileDone / fileSize) : 0; double all = Math.min(1d, (n + part) / t);
    totalBar.setProgress((int) (all * 1000));
    long spent = SystemClock.elapsedRealtime() - startedAt; String left = all > 0.02 && spent > 4000 ? "  •  faltam " + time((long) (spent * (1 - all) / all)) : "";
    progressTitle.setText("Enviando " + Math.min(total, n + 1) + " de " + total + "  •  " + (int) (all * 100) + "%" + left);
    boolean known = phase.equals("Enviando") && fileSize > 0; fileBar.setIndeterminate(!known); if (known) fileBar.setProgress((int) (part * 1000));
    progressFile.setText(phase + ": " + current + (known ? "  (" + size(fileDone) + " de " + size(fileSize) + ")" : "")); fileBar.setVisibility(View.VISIBLE);
  }
  private static String time(long ms) { long s = ms / 1000; return s < 60 ? s + " s" : s < 3600 ? s / 60 + " min " + s % 60 + " s" : s / 3600 + " h " + s % 3600 / 60 + " min"; }
  private static String size(long b) { return b < 1048576 ? Math.max(1, b / 1024) + " KB" : String.format(new Locale("pt", "BR"), "%.1f MB", b / 1048576d); }

  private void end(String why) {
    sending = false; busy = false; getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    int missing = total - finished; totalBar.setProgress((int) (1000L * finished / Math.max(1, total))); fileBar.setIndeterminate(false); fileBar.setVisibility(View.GONE); cancel.setVisibility(View.GONE);
    progressTitle.setText(cancelled ? "Envio cancelado: " + finished + " de " + total + " enviados" : missing == 0 ? "✓ Pronto: " + finished + " de " + total + " enviados" : finished + " de " + total + " enviados, " + missing + " não foram");
    progressFile.setText(missing == 0 ? "Tudo está no computador." : "Os que faltaram continuam no celular. Veja o motivo na lista; para tentar de novo, use Mais, Repetir os que faltaram.");
    progressFile.setSingleLine(false); if (why != null) say(why); rows.reload();
  }
  private void cancelSend() { if (!sending) return; cancelled = true; cancel.setEnabled(false); if (client != null) client.cancel(); say("Cancelando… nenhum outro original será apagado."); }

  private void mark(Job j, String state) { j.state = state; persistOk = store.save(Collections.singletonList(j)); }
  private void guard() throws IOException { if (!persistOk) throw new IOException("Fila não gravada"); if (cancelled || Thread.currentThread().isInterrupted()) throw new IOException("Cancelado"); }
  private InputStream source(Uri u) throws IOException { InputStream in = getContentResolver().openInputStream(u); if (in == null) throw new IOException("Origem indisponível"); return in; }
  private static final class Digest { final long size; final String sha; Digest(long n, String s) { size = n; sha = s; } }
  private Digest digest(Uri uri) throws Exception {
    MessageDigest md = MessageDigest.getInstance("SHA-256"); long n = 0;
    try (InputStream in = source(uri)) { byte[] b = new byte[65536]; int r; while ((r = in.read(b)) != -1) { guard(); md.update(b, 0, r); n = Math.addExact(n, r); } }
    return new Digest(n, Protocol.hex(md.digest()));
  }

  /** Envia um arquivo. Devolve false só quando o PC não respondeu ou desfez o vínculo. */
  private boolean execute(Job j, PinnedClient c) {
    boolean network = false;
    try {
      guard(); phase = "Conferindo"; mark(j, "Conferindo"); Digest d = digest(j.uri); guard();
      if (j.size >= 0 && (j.size != d.size || !j.sha.equals(d.sha))) { mark(j, "Origem alterada: escolha o arquivo de novo"); return true; }
      j.size = d.size; j.sha = d.sha; fileSize = d.size; mark(j, "Enviando"); guard(); network = true; JSONObject receipt = c.getReceipt(j.id);
      if (receipt == null) {
        phase = "Enviando";
        try (InputStream in = source(j.uri)) { receipt = c.upload(j.id, j.name, j.size, j.sha, in, (n, all) -> { guard(); fileDone = n; }); }
        catch (Exception e) {
          guard(); receipt = c.getReceipt(j.id);
          if (receipt == null) { String m = String.valueOf(e.getMessage()); mark(j, m.equals("HTTP 409") ? "Já existe no PC um arquivo com este nome" : m.equals("HTTP 413") ? "Falhou: grande demais" : m.equals("HTTP 503") ? "Falhou: o PC não conseguiu gravar (confira o espaço no disco)" : "Falhou: o PC recusou ou a conexão caiu"); return true; }
        }
      }
      phase = "Confirmando"; guard(); if (!c.verify(receipt, j.id, j.name, j.size, j.sha)) { mark(j, "Recibo inválido; original mantido"); return true; }
      if (!j.move) { mark(j, "Copiado"); return true; }
      mark(j, "Recebido; confirmando original"); guard(); Digest now = digest(j.uri); guard();
      if (now.size != j.size || !now.sha.equals(j.sha)) { mark(j, "Recebido; o original mudou e foi mantido"); return true; }
      if (!Protocol.deleteAllowed(j.move, true, cancelled, persistOk, canDelete(j.uri), j.size, j.sha, now.size, now.sha)) { mark(j, "Recebido; o Android não deixou apagar o original"); return true; }
      guard();
      try { mark(j, DocumentsContract.deleteDocument(getContentResolver(), j.uri) ? "Movido" : "Recebido; não apagou o original, confira"); }
      catch (Exception e) { mark(j, "Recebido; não apagou o original, confira"); }
      return true;
    } catch (Exception e) {
      mark(j, cancelled ? "Cancelado; original mantido" : network ? "Falhou: o PC não respondeu" : "Falhou: não foi possível ler o arquivo no celular"); return cancelled || !network;
    } finally { c.cancel(); }
  }
  private boolean canDelete(Uri uri) { try (Cursor c = getContentResolver().query(uri, new String[]{DocumentsContract.Document.COLUMN_FLAGS}, null, null, null)) { return c != null && c.moveToFirst() && (c.getInt(0) & DocumentsContract.Document.FLAG_SUPPORTS_DELETE) != 0; } catch (Exception e) { return false; } }

  @Override protected void onDestroy() { cancelled = true; sending = false; ui.removeCallbacksAndMessages(null); if (client != null) client.cancel(); io.shutdownNow(); super.onDestroy(); }
}
