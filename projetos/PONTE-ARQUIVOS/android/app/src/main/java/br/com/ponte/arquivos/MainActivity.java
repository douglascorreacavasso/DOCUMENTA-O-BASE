package br.com.ponte.arquivos;
import android.app.*;
import android.os.*;
import android.content.*;
import android.database.Cursor;
import android.net.Uri;
import android.provider.DocumentsContract;
import android.provider.OpenableColumns;
import android.graphics.Color;
import android.view.View;
import android.widget.*;
import android.text.*;
import java.io.*;
import java.security.MessageDigest;
import java.util.*;
import java.util.concurrent.*;
import org.json.*;

public final class MainActivity extends Activity {
 private static final int PICK=11,TREE=12;
 private final ExecutorService io=Executors.newSingleThreadExecutor();
 private final ArrayList<Item> selected=new ArrayList<>(), visible=new ArrayList<>();
 private final ArrayList<Job> jobs=new ArrayList<>();
 private final ArrayDeque<String> folders=new ArrayDeque<>();
 private Uri treeUri; private PinnedClient client; private volatile boolean cancelled,busy,persistOk=true;
 private EditText ip,port,pin,code,search;private TextView status,queue,pathLabel;private LinearLayout listing;private ProgressBar progress;
 private static final int BG=0xff10243a, TEXT=0xffe7f3ff, CYAN=0xff26d7d9;
 static final class Item {Uri uri;String name,docId;boolean folder,checked;Item(Uri u,String n,String d,boolean f){uri=u;name=n;docId=d;folder=f;}}
 static final class Job {final String id;final Uri uri;final String name;final boolean move; String sha="",state="Na fila",endpoint="",fingerprint="";long size=-1;
  Job(String id,Uri uri,String name,boolean move){this.id=id;this.uri=uri;this.name=name;this.move=move;}
  JSONObject json()throws JSONException{return new JSONObject().put("id",id).put("uri",uri.toString()).put("name",name).put("move",move).put("sha",sha).put("size",size).put("state",state).put("endpoint",endpoint).put("fingerprint",fingerprint);}
  static Job read(JSONObject j)throws JSONException{Job x=new Job(j.getString("id"),Uri.parse(j.getString("uri")),j.getString("name"),j.getBoolean("move"));x.sha=j.optString("sha");x.size=j.optLong("size",-1);x.state=j.optString("state","Na fila");x.endpoint=j.optString("endpoint");x.fingerprint=j.optString("fingerprint");return x;}}
 @Override public void onCreate(Bundle b){super.onCreate(b);
  getWindow().setStatusBarColor(BG);getWindow().setNavigationBarColor(BG);
  ScrollView root=new ScrollView(this);LinearLayout layout=new LinearLayout(this);layout.setOrientation(LinearLayout.VERTICAL);layout.setPadding(20,30,20,30);layout.setBackgroundColor(BG);root.addView(layout);setContentView(root); root.setOnApplyWindowInsetsListener((v,insets)->{layout.setPadding(20,30+insets.getSystemWindowInsetTop(),20,30+insets.getSystemWindowInsetBottom());return insets;});
  TextView title=label("PONTE  •  ARQUIVOS",26);title.setTextColor(CYAN);layout.addView(title);
  layout.addView(label("Conexão local HTTPS verificada",16));
  ip=edit("IPv4 privado do computador",android.text.InputType.TYPE_CLASS_TEXT);port=edit("Porta",android.text.InputType.TYPE_CLASS_NUMBER);pin=edit("Fingerprint SHA-256 (64 hex)",android.text.InputType.TYPE_CLASS_TEXT);code=edit("Código de 8 dígitos",android.text.InputType.TYPE_CLASS_NUMBER|android.text.InputType.TYPE_NUMBER_VARIATION_PASSWORD);
  layout.addView(ip);layout.addView(port);layout.addView(pin);layout.addView(code);
  layout.addView(button("Parear e verificar PC",v->pair()));
  status=label("Desconectado. Compare o fingerprint exibido no computador.",14);layout.addView(status);
  LinearLayout tools=row();tools.addView(button("Selecionar arquivos",v->pick(false)),weight());tools.addView(button("Explorar pasta",v->pick(true)),weight());layout.addView(tools);
  pathLabel=label("Arquivos selecionados",14);layout.addView(pathLabel);
  layout.addView(button("Voltar uma pasta",v->{if(!busy&&treeUri!=null&&folders.size()>1){folders.pop();loadFolder();}}));
  search=edit("Buscar nesta pasta / seleção",android.text.InputType.TYPE_CLASS_TEXT);layout.addView(search);
  listing=new LinearLayout(this);listing.setOrientation(LinearLayout.VERTICAL);layout.addView(listing);
  search.addTextChangedListener(new TextWatcher(){public void beforeTextChanged(CharSequence s,int start,int count,int after){}public void onTextChanged(CharSequence s,int a,int before,int count){render();}public void afterTextChanged(Editable e){}});
  LinearLayout actions=row();actions.addView(button("Copiar para PC",v->enqueue(false)),weight());actions.addView(button("Mover para PC",v->enqueue(true)),weight());layout.addView(actions);
  progress=new ProgressBar(this,null,android.R.attr.progressBarStyleHorizontal);progress.setMax(1000);layout.addView(progress);
  LinearLayout controls=row();controls.addView(button("Cancelar",v->{cancelled=true;if(client!=null)client.cancel();status.setText("Cancelamento solicitado; nenhuma nova exclusão será iniciada.");}),weight());controls.addView(button("Repetir pendentes",v->retry()),weight());layout.addView(controls);
  layout.addView(button("Reassociar pendentes após reinício do PC",v->rebindPending()));
  layout.addView(button("Limpar concluídos / esquecer seleção",v->{if(!busy){jobs.removeIf(j->done(j.state));selected.clear();visible.clear();treeUri=null;folders.clear();if(jobs.isEmpty())forgetGrants();save();render();showQueue();}}));
  queue=label("",13);layout.addView(queue);restore();render();showQueue();
 }
 private LinearLayout row(){LinearLayout l=new LinearLayout(this);l.setOrientation(LinearLayout.HORIZONTAL);return l;}
 private LinearLayout.LayoutParams weight(){return new LinearLayout.LayoutParams(0,LinearLayout.LayoutParams.WRAP_CONTENT,1);}
 private TextView label(String s,int sp){TextView t=new TextView(this);t.setText(s);t.setTextSize(sp);t.setTextColor(TEXT);t.setPadding(0,8,0,8);return t;}
 private EditText edit(String hint,int type){EditText e=new EditText(this);e.setHint(hint);e.setTextColor(TEXT);e.setHintTextColor(0xffa5bfd4);e.setInputType(type);e.setSingleLine(true);return e;}
 private Button button(String s,View.OnClickListener c){Button b=new Button(this);b.setText(s);b.setAllCaps(false);b.setOnClickListener(c);return b;}
 private void say(String s){runOnUiThread(()->status.setText(s));}
 private void pair(){if(busy)return;String p=ip.getText().toString().trim(),pt=port.getText().toString().trim(),f=pin.getText().toString().trim().toLowerCase(Locale.ROOT),c=code.getText().toString().trim();code.setText("");
  new AlertDialog.Builder(this).setTitle("Confirme a identidade do PC").setMessage("Compare no computador o SHA-256 completo:\n"+f+"\nConectar somente se for idêntico.").setNegativeButton("Cancelar",null).setPositiveButton("Fingerprint confirmado",(d,w)->{
   busy=true;cancelled=false;if(client!=null){client.cancel();client=null;}io.execute(()->{try{PinnedClient next=new PinnedClient(Protocol.endpoint(p,pt),f);next.pair(c);if(cancelled){next.cancel();return;}client=next;say("PC pareado. Token temporário somente na memória.");}catch(Exception e){say("Pareamento falhou. Confira endereço, código e fingerprint.");}finally{busy=false;}});
  }).show();
 }
 private void pick(boolean tree){if(busy)return;Intent i=new Intent(tree?Intent.ACTION_OPEN_DOCUMENT_TREE:Intent.ACTION_OPEN_DOCUMENT);if(!tree){i.setType("*/*");i.addCategory(Intent.CATEGORY_OPENABLE);i.putExtra(Intent.EXTRA_ALLOW_MULTIPLE,true);}i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION|Intent.FLAG_GRANT_WRITE_URI_PERMISSION|Intent.FLAG_GRANT_PERSISTABLE_URI_PERMISSION);startActivityForResult(i,tree?TREE:PICK);}
 @Override protected void onActivityResult(int req,int result,Intent data){super.onActivityResult(req,result,data);if(result!=RESULT_OK||data==null||busy)return;int flags=data.getFlags()&(Intent.FLAG_GRANT_READ_URI_PERMISSION|Intent.FLAG_GRANT_WRITE_URI_PERMISSION);
  if(req==TREE&&data.getData()!=null){treeUri=data.getData();grant(treeUri,flags);selected.clear();folders.clear();folders.push(DocumentsContract.getTreeDocumentId(treeUri));loadFolder();}
  else if(req==PICK){treeUri=null;folders.clear();visible.clear();selected.clear();ClipData clip=data.getClipData();if(clip!=null){for(int i=0;i<clip.getItemCount();i++)addPicked(clip.getItemAt(i).getUri(),flags);}else if(data.getData()!=null)addPicked(data.getData(),flags);pathLabel.setText("Arquivos selecionados pelo Android");render();}
 }
 private void grant(Uri u,int flags){try{getContentResolver().takePersistableUriPermission(u,flags);}catch(SecurityException ignored){/* grant might only be transient; retry can require reselection */}}
 private void addPicked(Uri u,int flags){if(u==null||!"content".equals(u.getScheme()))return;grant(u,flags);String name=nameOf(u);Item item=new Item(u,name,null,false);item.checked=true;visible.add(item);if(selected.stream().noneMatch(x->x.uri.equals(u)))selected.add(item);}
 private String nameOf(Uri u){try(Cursor c=getContentResolver().query(u,new String[]{OpenableColumns.DISPLAY_NAME},null,null,null)){if(c!=null&&c.moveToFirst()&&!c.isNull(0))return c.getString(0);}catch(Exception ignored){}return "arquivo";}
 private void loadFolder(){if(treeUri==null||folders.isEmpty())return;visible.clear();pathLabel.setText("Pasta autorizada: nível "+folders.size());Uri children=DocumentsContract.buildChildDocumentsUriUsingTree(treeUri,folders.peek());
  String[] cols={DocumentsContract.Document.COLUMN_DOCUMENT_ID,DocumentsContract.Document.COLUMN_DISPLAY_NAME,DocumentsContract.Document.COLUMN_MIME_TYPE,DocumentsContract.Document.COLUMN_FLAGS};
  try(Cursor c=getContentResolver().query(children,cols,null,null,null)){if(c!=null)while(c.moveToNext()){String id=c.getString(0);boolean dir=DocumentsContract.Document.MIME_TYPE_DIR.equals(c.getString(2));if(!dir&&(c.getInt(3)&DocumentsContract.Document.FLAG_VIRTUAL_DOCUMENT)!=0)continue;
    Uri uri=DocumentsContract.buildDocumentUriUsingTree(treeUri,id);Item item=new Item(uri,c.getString(1),id,dir);item.checked=selected.stream().anyMatch(x->x.uri.equals(uri));visible.add(item);}}
  catch(Exception e){say("Não foi possível abrir a pasta autorizada.");}render();
 }
 private void render(){if(listing==null)return;listing.removeAllViews();String q=search==null?"":search.getText().toString().toLowerCase(Locale.ROOT);
  for(Item item:visible){if(item.name==null||!item.name.toLowerCase(Locale.ROOT).contains(q))continue;
   if(item.folder){listing.addView(button("📁 "+item.name,v->{if(!busy){folders.push(item.docId);loadFolder();}}));}
   else{CheckBox box=new CheckBox(this);box.setTextColor(TEXT);box.setText(item.name);box.setChecked(item.checked);box.setOnCheckedChangeListener((b,checked)->{if(busy){b.setChecked(item.checked);return;}item.checked=checked;selected.removeIf(x->x.uri.equals(item.uri));if(checked)selected.add(item);});listing.addView(box);}
  }listing.addView(label(selected.size()+" selecionado(s)",14));
 }
 private void enqueue(boolean move){if(busy||client==null||client.token==null){say("Pareie o PC antes de transferir.");return;}if(selected.isEmpty()){say("Selecione os arquivos.");return;}
  Runnable run=()->{for(Item item:selected){if(!Protocol.validName(item.name)){say("Nome incompatível com Windows; renomeie no Android.");continue;}Job j=new Job(UUID.randomUUID().toString(),item.uri,item.name,move);j.endpoint=client.endpoint;j.fingerprint=client.pin;jobs.add(j);}save();begin();};
  if(move)new AlertDialog.Builder(this).setTitle("Mover "+selected.size()+" arquivo(s)?").setMessage("Os originais serão excluídos somente depois de recibo autenticado e verificação integral de conteúdo. Falha, cancelamento ou alteração mantêm o original.").setNegativeButton("Cancelar",null).setPositiveButton("Confirmar mover",(d,w)->run.run()).show();else run.run();
 }
 private boolean done(String s){return s.equals("Copiado")||s.equals("Movido")||s.equals("Recebido; original já ausente");}
 private void retry(){if(busy||client==null||client.token==null)return;new AlertDialog.Builder(this).setTitle("Repetir pendentes?").setMessage("Mesmo ID, mesmo computador e mesmo conteúdo. Para tarefas de mover, a exclusão só ocorrerá após novo recibo válido.").setNegativeButton("Cancelar",null).setPositiveButton("Repetir",(d,w)->begin()).show();}
 private void rebindPending(){
  if(busy||client==null||client.token==null){say("Pareie o PC com novo fingerprint primeiro.");return;}
  final PinnedClient c=client;int n=0;for(Job j:jobs)if(Protocol.rebindAllowed(true,done(j.state),j.endpoint,c.endpoint,j.fingerprint,c.pin))n++;
  if(n==0){say("Nenhuma tarefa pendente deste mesmo endereço com fingerprint anterior.");return;}
  new AlertDialog.Builder(this).setTitle("Reassociar "+n+" pendente(s)?").setMessage("Confirme que este é o MESMO computador e a MESMA pasta de recebimento, após reinício. Novo SHA-256:\n"+c.pin+"\nUUID e hash originais serão preservados. Não haverá transferência nem exclusão automática; depois use Repetir pendentes.").setNegativeButton("Cancelar",null).setPositiveButton("Confirmo mesmo PC e pasta",(d,w)->{
    if(busy||client!=c)return;
    for(Job j:jobs)if(Protocol.rebindAllowed(true,done(j.state),j.endpoint,c.endpoint,j.fingerprint,c.pin)){j.fingerprint=c.pin;j.state="Reassociado; toque Repetir";}
    save();say(persistOk?"Reassociado; nenhum arquivo enviado ou apagado.":"Fila não persistida; transferência bloqueada.");
  }).show();
 }
 private void begin(){if(busy)return;save();if(!persistOk){say("Não foi possível persistir fila; originais mantidos.");return;}cancelled=false;busy=true;final PinnedClient c=client;io.execute(()->{try{for(Job j:new ArrayList<>(jobs)){if(cancelled)break;if(done(j.state))continue;if(!c.endpoint.equals(j.endpoint)||!c.pin.equals(j.fingerprint)){j.state="Outro PC: tarefa preservada";save();continue;}execute(j,c);}}finally{busy=false;runOnUiThread(()->{showQueue();progress.setProgress(0);});}});}
 private void guard()throws IOException{if(!persistOk)throw new IOException("Fila não persistida");if(cancelled||Thread.currentThread().isInterrupted())throw new IOException("Cancelado");}
 private InputStream source(Uri u)throws IOException{InputStream in=getContentResolver().openInputStream(u);if(in==null)throw new IOException("Origem indisponível");return in;}
 private static final class Digest {final long size;final String sha;Digest(long n,String s){size=n;sha=s;}}
 private Digest digest(Uri uri)throws Exception{MessageDigest md=MessageDigest.getInstance("SHA-256");long n=0;try(InputStream in=source(uri)){byte[] b=new byte[65536];int r;while((r=in.read(b))!=-1){guard();md.update(b,0,r);n=Math.addExact(n,r);}}return new Digest(n,Protocol.hex(md.digest()));}
 private void execute(Job j,PinnedClient c){try{guard();j.state="Verificando origem";save();Digest d=digest(j.uri);guard();
   if(j.size>=0&&(j.size!=d.size||!j.sha.equals(d.sha))){j.state="Origem alterada: selecione novamente";save();return;}
   j.size=d.size;j.sha=d.sha;save();guard();JSONObject receipt=c.getReceipt(j.id);
   if(receipt==null){j.state="Enviando";save();try(InputStream in=source(j.uri)){
      try{receipt=c.upload(j.id,j.name,j.size,j.sha,in,(n,total)->{guard();runOnUiThread(()->progress.setProgress(total==0?1000:(int)(1000d*n/total)));});}catch(Exception e){guard();receipt=c.getReceipt(j.id);if(receipt==null)throw e;}
   }}guard();if(!c.verify(receipt,j.id,j.name,j.size,j.sha)){j.state="Recibo inválido; original preservado";save();return;}
   if(!j.move){j.state="Copiado";save();return;}j.state="Recebido; confirmando original";save();guard();Digest now=digest(j.uri);guard();if(now.size!=j.size||!now.sha.equals(j.sha)){j.state="Recebido; origem alterada! preservada";save();return;}
   if(!Protocol.deleteAllowed(j.move,true,cancelled,persistOk,canDelete(j.uri),j.size,j.sha,now.size,now.sha)){j.state="Recebido; exclusão bloqueada, original mantido";save();return;}guard();
   try{boolean deleted=DocumentsContract.deleteDocument(getContentResolver(),j.uri);j.state=deleted?"Movido":"Recebido; exclusão não confirmada, verifique origem";}
   catch(Exception e){j.state="Recebido; exclusão não confirmada. Verifique a origem.";}save();
  }catch(Exception e){j.state=cancelled?"Cancelado; original preservado":"Falhou; original preservado. Repetir com mesmo ID.";save();}finally{c.cancel();}
 }
 private boolean canDelete(Uri uri){try(Cursor c=getContentResolver().query(uri,new String[]{DocumentsContract.Document.COLUMN_FLAGS},null,null,null)){return c!=null&&c.moveToFirst()&&(c.getInt(0)&DocumentsContract.Document.FLAG_SUPPORTS_DELETE)!=0;}catch(Exception e){return false;}}
 private synchronized void save(){JSONArray a=new JSONArray();try{for(Job j:jobs)a.put(j.json());persistOk=getSharedPreferences("queue",MODE_PRIVATE).edit().putString("jobs",a.toString()).commit();}catch(Exception ignored){persistOk=false;}runOnUiThread(this::showQueue);}
 private void forgetGrants(){for(android.content.UriPermission p:getContentResolver().getPersistedUriPermissions()){try{int f=(p.isReadPermission()?Intent.FLAG_GRANT_READ_URI_PERMISSION:0)|(p.isWritePermission()?Intent.FLAG_GRANT_WRITE_URI_PERMISSION:0);getContentResolver().releasePersistableUriPermission(p.getUri(),f);}catch(Exception ignored){}}}
 private void restore(){try{JSONArray a=new JSONArray(getSharedPreferences("queue",MODE_PRIVATE).getString("jobs","[]"));for(int i=0;i<a.length();i++){Job j=Job.read(a.getJSONObject(i));if(!done(j.state))j.state="Pendente: pareie e repita";jobs.add(j);}}catch(Exception ignored){}}
 private void showQueue(){if(queue==null)return;StringBuilder s=new StringBuilder("Fila de transferências\n");for(Job j:jobs)s.append(j.move?"Mover ":"Copiar ").append(j.name).append(" — ").append(j.state).append('\n');queue.setText(s.toString());}
 @Override protected void onDestroy(){cancelled=true;if(client!=null)client.cancel();io.shutdownNow();super.onDestroy();}
}