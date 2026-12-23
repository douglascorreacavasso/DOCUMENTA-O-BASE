package br.com.ponte.arquivos;
import javax.net.ssl.*;
import java.security.MessageDigest;
import java.security.SecureRandom;
import java.security.cert.X509Certificate;
import java.security.cert.CertificateException;
import java.net.URL;
import java.io.*;
import java.nio.charset.StandardCharsets;
import org.json.JSONObject;

final class PinnedClient {
 final String endpoint,pin; final SSLSocketFactory factory; volatile String token;
 volatile HttpsURLConnection active;
 PinnedClient(String endpoint,String pin)throws Exception {
  this.endpoint=endpoint;this.pin=pin.toLowerCase(java.util.Locale.ROOT);
  if(!Protocol.isSha(this.pin))throw new IllegalArgumentException("Fingerprint SHA-256 inválido");
  X509TrustManager tm=new X509TrustManager(){
   public X509Certificate[] getAcceptedIssuers(){return new X509Certificate[0];}
   public void checkClientTrusted(X509Certificate[] c,String a)throws CertificateException{throw new CertificateException("client cert unsupported");}
   public void checkServerTrusted(X509Certificate[] c,String a)throws CertificateException{
    if(c==null||c.length==0)throw new CertificateException("cert absent");
    try {c[0].checkValidity();if(!Protocol.safeEquals(PinnedClient.this.pin,Protocol.hex(MessageDigest.getInstance("SHA-256").digest(c[0].getEncoded()))))throw new CertificateException("pin mismatch");}catch(CertificateException e){throw e;}catch(Exception e){throw new CertificateException(e);}
   }
  };
  SSLContext ssl=SSLContext.getInstance("TLS");ssl.init(null,new TrustManager[]{tm},new SecureRandom());factory=ssl.getSocketFactory();
 }
 HttpsURLConnection open(String path,String method,boolean auth)throws Exception {
  if(auth&&(token==null||token.isEmpty()))throw new IOException("Pareie primeiro");
  URL url=new URL(endpoint+path); HttpsURLConnection c=(HttpsURLConnection)url.openConnection(java.net.Proxy.NO_PROXY);
  c.setSSLSocketFactory(factory);c.setHostnameVerifier((hostname,session)->{
   try{if(!hostname.equals(new URL(endpoint).getHost()))return false;
    X509Certificate cert=(X509Certificate)session.getPeerCertificates()[0];cert.checkValidity();
    return Protocol.safeEquals(pin,Protocol.hex(MessageDigest.getInstance("SHA-256").digest(cert.getEncoded())));
   }catch(Exception e){return false;}
  });
  c.setInstanceFollowRedirects(false);c.setConnectTimeout(12000);c.setReadTimeout(20000);c.setRequestMethod(method);
  if(auth)c.setRequestProperty("Authorization","Bearer "+token);active=c;return c;
 }
 JSONObject response(HttpsURLConnection c,int... allowed)throws Exception {
  int status=c.getResponseCode();boolean ok=false;for(int s:allowed)if(s==status)ok=true;
  if(!ok){c.disconnect();active=null;throw new IOException("HTTP "+status);}
  try(InputStream in=c.getInputStream();ByteArrayOutputStream bytes=new ByteArrayOutputStream()){
   byte[] buf=new byte[4096];int n;while((n=in.read(buf))!=-1){if(bytes.size()+n>65536)throw new IOException("Resposta excessiva");bytes.write(buf,0,n);}
   JSONObject j=new JSONObject(bytes.toString("UTF-8"));if(!Protocol.SCHEMA.equals(j.optString("schema")))throw new IOException("Protocolo incompatível");return j;
  }finally{c.disconnect();active=null;}
 }
 void pair(String code)throws Exception{
  if(!code.matches("[0-9]{8}"))throw new IOException("Código deve ter 8 dígitos");
  HttpsURLConnection h=open("/v1/health","GET",false);JSONObject health=response(h,200);if(!"ready".equals(health.optString("status")))throw new IOException("PC indisponível");
  byte[] b=new JSONObject().put("code",code).toString().getBytes(StandardCharsets.UTF_8);
  HttpsURLConnection c=open("/v1/pair","POST",false);c.setRequestProperty("Content-Type","application/json");c.setDoOutput(true);c.setFixedLengthStreamingMode(b.length);
  try(OutputStream o=c.getOutputStream()){o.write(b);} JSONObject j=response(c,200,201);
  String t=j.optString("token");if(!t.matches("[A-Za-z0-9_-]{32,256}"))throw new IOException("Token inválido");token=t;
 }
 /** Sinal de vida: devolve se o PC tem internet (null se ele ainda não sabe). */
 Boolean ping(boolean internet)throws Exception {
  HttpsURLConnection c=open("/v1/ping","GET",true);c.setConnectTimeout(4000);c.setReadTimeout(4000);c.setRequestProperty("X-Internet",internet?"1":"0");
  JSONObject j=response(c,200);return j.isNull("internet")?null:j.getBoolean("internet");
 }
 JSONObject getReceipt(String id)throws Exception {
  HttpsURLConnection c=open("/v1/files/"+id,"GET",true);if(c.getResponseCode()==404){c.disconnect();active=null;return null;}return response(c,200);
 }
 JSONObject upload(String id,String name,long size,String sha,InputStream source,Progress progress)throws Exception {
  HttpsURLConnection c=open("/v1/files/"+id,"PUT",true);c.setRequestProperty("Content-Type","application/octet-stream");
  c.setRequestProperty("X-File-Name-B64",Protocol.nameB64(name));c.setRequestProperty("X-File-SHA256",sha);c.setDoOutput(true);c.setFixedLengthStreamingMode(size);
  try(OutputStream o=c.getOutputStream()){byte[] b=new byte[65536];long done=0;int n;while((n=source.read(b))!=-1){if(done+n>size)throw new IOException("Origem mudou");o.write(b,0,n);done+=n;progress.update(done,size);}if(done!=size)throw new IOException("Origem mudou");}
  return response(c,200,201);
 }
 boolean verify(JSONObject j,String id,String name,long size,String sha)throws Exception{
  return j!=null&&Protocol.receiptMatches(token,id,name,size,sha,j.optString("schema"),j.optString("id"),j.optString("name"),j.optLong("size",-1),j.optString("sha256"),j.optString("status"),j.optString("receipt"));
 }
 void cancel(){HttpsURLConnection c=active;if(c!=null)c.disconnect();}
 interface Progress{void update(long done,long total)throws IOException;}
}