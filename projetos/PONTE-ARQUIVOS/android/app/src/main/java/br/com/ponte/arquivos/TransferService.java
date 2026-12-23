package br.com.ponte.arquivos;

import android.app.*;
import android.content.*;
import android.content.pm.ServiceInfo;
import android.database.Cursor;
import android.net.Uri;
import android.os.*;
import android.provider.DocumentsContract;
import java.io.*;
import java.security.MessageDigest;
import java.util.*;
import java.util.concurrent.*;
import org.json.JSONObject;
import br.com.ponte.arquivos.Fila.Job;

/** Owns an explicitly requested transfer independently of Activity lifecycle. No pairing secrets on disk. */
public final class TransferService extends Service {
  private static final int ID = 4102;
  private static final String CHANNEL = "ponte_envio";
  private static final String CANCEL = "br.com.ponte.aba.CANCEL";
  static final class Session {
    final PinnedClient client;
    final ArrayList<Job> all, todo;
    final long startedAt = SystemClock.elapsedRealtime();
    volatile boolean cancelled, running = true, persistOk = true;
    volatile int finished, failed;
    volatile long fileDone, fileSize;
    volatile String current = "", phase = "Preparando", why;
    Session(PinnedClient c, List<Job> all, List<Job> todo) { this.client=c; this.all=new ArrayList<>(all); this.todo=new ArrayList<>(todo); }
  }
  private static volatile Session active;
  static Session current() { return active; }
  static synchronized Session start(Context context, PinnedClient c, List<Job> all, List<Job> todo) {
    if (active != null && active.running) throw new IllegalStateException("Envio em andamento");
    Session next = new Session(c, all, todo); active=next;
    try { context.startForegroundService(new Intent(context, TransferService.class)); }
    catch (RuntimeException e) { next.why="Android não permitiu iniciar o envio. Abra o aplicativo e tente de novo."; next.running=false; throw e; }
    return next;
  }
  static void cancel(Session s) { if (s != null && s.running) { s.cancelled=true; s.client.cancel(); } }
  private final ExecutorService worker = Executors.newSingleThreadExecutor();
  private final Handler main = new Handler(Looper.getMainLooper());
  private Session session;
  private Fila store;
  private PowerManager.WakeLock wake;
  @Override public IBinder onBind(Intent i) { return null; }
  @Override public int onStartCommand(Intent intent,int flags,int id) {
    if (intent != null && CANCEL.equals(intent.getAction())) { cancel(session); return START_NOT_STICKY; }
    if (session != null && session.running) return START_NOT_STICKY;
    session=active;
    if(session==null || !session.running) { stopSelf(); return START_NOT_STICKY; }
    NotificationManager nm=getSystemService(NotificationManager.class);
    nm.createNotificationChannel(new NotificationChannel(CHANNEL,"Transferências PONTE",NotificationManager.IMPORTANCE_LOW));
    if (Build.VERSION.SDK_INT >= 29) startForeground(ID, notification(), ServiceInfo.FOREGROUND_SERVICE_TYPE_DATA_SYNC); else startForeground(ID,notification());
    store=new Fila(this);
    PowerManager pm=getSystemService(PowerManager.class);
    if(pm!=null) { wake=pm.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK,"Ponte:Envio"); wake.setReferenceCounted(false); wake.acquire(6L*60*60*1000); }
    main.post(refresh);
    worker.execute(this::run);
    return START_NOT_STICKY;
  }
  private Notification notification(){
    PendingIntent open=PendingIntent.getActivity(this,1,new Intent(this,MainActivity.class),PendingIntent.FLAG_IMMUTABLE|PendingIntent.FLAG_UPDATE_CURRENT);
    PendingIntent cancel=PendingIntent.getService(this,2,new Intent(this,TransferService.class).setAction(CANCEL),PendingIntent.FLAG_IMMUTABLE|PendingIntent.FLAG_UPDATE_CURRENT);
    int total=session==null?0:session.todo.size(), done=session==null?0:session.finished;
    return new Notification.Builder(this,CHANNEL).setSmallIcon(R.drawable.ic_ponte).setContentTitle("PONTE Arquivos: transferência")
      .setContentText(done+" de "+total+" enviados").setOnlyAlertOnce(true).setOngoing(true).setContentIntent(open)
      .setProgress(Math.max(1,total),done,false).addAction(new Notification.Action.Builder(android.R.drawable.ic_menu_close_clear_cancel,"Cancelar",cancel).build()).build();
  }
  private final Runnable refresh=new Runnable(){ public void run(){ if(session!=null&&session.running){ getSystemService(NotificationManager.class).notify(ID,notification()); main.postDelayed(this,1000); } } };
  private void run(){
    try {
      for(Job j:session.todo){
        if(session.cancelled || !session.persistOk) break;
        session.current=j.name; session.fileDone=0; session.fileSize=0;
        boolean reached=false;
        for(int attempt=0;attempt<3 && !session.cancelled && session.persistOk;attempt++){
          if(attempt>0){ session.phase="Reconectando ao mesmo PC"; try{Thread.sleep(attempt*2000L);}catch(InterruptedException ex){Thread.currentThread().interrupt();session.cancelled=true;break;} }
          reached=execute(j,session.client); if(reached || j.done()) break;
        }
        if(j.done()) session.finished++; else if(!session.cancelled) session.failed++;
        if(!reached&&!session.cancelled){session.why="PC não respondeu após 3 tentativas. Fila preservada; leia o QR Code novamente se necessário.";break;}
      }
      if(!session.persistOk) session.why="Impossível gravar a fila; originais mantidos.";
    }finally{
      main.post(()->{ session.running=false; if(wake!=null&&wake.isHeld())wake.release(); stopForeground(STOP_FOREGROUND_REMOVE); stopSelf(); });
    }
  }
  @Override public void onTimeout(int id, int type) { cancel(session); if(wake!=null&&wake.isHeld())wake.release(); stopForeground(STOP_FOREGROUND_REMOVE); stopSelf(); }
  @Override public void onDestroy(){ main.removeCallbacksAndMessages(null); if(session!=null&&session.running)cancel(session); worker.shutdownNow(); if(wake!=null&&wake.isHeld())wake.release(); super.onDestroy(); }

  private void mark(Job j, String state) { j.state = state; session.persistOk = session.persistOk && store.save(Collections.singletonList(j)); }
  private void guard() throws IOException { if (!session.persistOk) throw new IOException("Fila não gravada"); if (session.cancelled || Thread.currentThread().isInterrupted()) throw new IOException("Cancelado"); }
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
      guard(); session.phase = "Conferindo"; mark(j, "Conferindo"); Digest d = digest(j.uri); guard();
      if (j.size >= 0 && (j.size != d.size || !j.sha.equals(d.sha))) { mark(j, "Origem alterada: escolha o arquivo de novo"); return true; }
      j.size = d.size; j.sha = d.sha; session.fileSize = d.size; mark(j, "Enviando"); guard(); network = true; JSONObject receipt = c.getReceipt(j.id);
      if (receipt == null) {
        session.phase = "Enviando";
        try (InputStream in = source(j.uri)) { receipt = c.upload(j.id, j.name, j.size, j.sha, in, (n, all) -> { guard(); session.fileDone = n; }); }
        catch (Exception e) {
          guard(); receipt = c.getReceipt(j.id);
          if (receipt == null) { String m = String.valueOf(e.getMessage()); mark(j, m.equals("HTTP 409") ? "Já existe no PC um arquivo com este nome" : m.equals("HTTP 413") ? "Falhou: grande demais" : m.equals("HTTP 503") ? "Falhou: o PC não conseguiu gravar (confira o espaço no disco)" : "Falhou: o PC recusou ou a conexão caiu"); return m.equals("HTTP 409") || m.equals("HTTP 413") || m.equals("HTTP 503"); }
        }
      }
      session.phase = "Confirmando"; guard(); if (!c.verify(receipt, j.id, j.name, j.size, j.sha)) { mark(j, "Recibo inválido; original mantido"); return true; }
      if (!j.move) { mark(j, "Copiado"); return true; }
      mark(j, "Recebido; confirmando original"); guard(); Digest now = digest(j.uri); guard();
      if (now.size != j.size || !now.sha.equals(j.sha)) { mark(j, "Recebido; o original mudou e foi mantido"); return true; }
      if (!Protocol.deleteAllowed(j.move, true, session.cancelled, session.persistOk, canDelete(j.uri), j.size, j.sha, now.size, now.sha)) { mark(j, "Recebido; o Android não deixou apagar o original"); return true; }
      guard();
      try { mark(j, DocumentsContract.deleteDocument(getContentResolver(), j.uri) ? "Movido" : "Recebido; não apagou o original, confira"); }
      catch (Exception e) { mark(j, "Recebido; não apagou o original, confira"); }
      return true;
    } catch (Exception e) {
      mark(j, session.cancelled ? "Cancelado; original mantido" : network ? "Falhou: o PC não respondeu" : "Falhou: não foi possível ler o arquivo no celular"); return session.cancelled || !network;
    } finally { c.cancel(); }
  }
  private boolean canDelete(Uri uri) { try (Cursor c = getContentResolver().query(uri, new String[]{DocumentsContract.Document.COLUMN_FLAGS}, null, null, null)) { return c != null && c.moveToFirst() && (c.getInt(0) & DocumentsContract.Document.FLAG_SUPPORTS_DELETE) != 0; } catch (Exception e) { return false; } }


}
