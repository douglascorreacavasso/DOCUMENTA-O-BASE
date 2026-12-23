package br.com.ponte.arquivos;
import java.nio.charset.StandardCharsets;
import java.util.Base64;
import java.security.MessageDigest;
import java.util.Locale;
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;

public final class Protocol {
  public static final String SCHEMA="ponte.files.v1";
  public static String hex(byte[] a){StringBuilder s=new StringBuilder();for(byte b:a)s.append(String.format(Locale.ROOT,"%02x",b&255));return s.toString();}
  public static String nameB64(String name){return Base64.getUrlEncoder().withoutPadding().encodeToString(name.getBytes(StandardCharsets.UTF_8));}
  public static boolean isSha(String s){return s!=null&&s.matches("[0-9a-f]{64}");}
  public static String receipt(String token,String id,String name,long size,String sha)throws Exception{
    String payload=id+"\n"+nameB64(name)+"\n"+size+"\n"+sha+"\ncommitted";
    Mac m=Mac.getInstance("HmacSHA256");m.init(new SecretKeySpec(token.getBytes(StandardCharsets.UTF_8),"HmacSHA256"));
    return hex(m.doFinal(payload.getBytes(StandardCharsets.US_ASCII)));
  }
  public static boolean safeEquals(String a,String b){return a!=null&&b!=null&&MessageDigest.isEqual(a.getBytes(StandardCharsets.US_ASCII),b.getBytes(StandardCharsets.US_ASCII));}
  public static boolean receiptMatches(String token,String expectedId,String expectedName,long expectedSize,String expectedSha,String schema,String id,String name,long size,String sha,String status,String hmac)throws Exception {
    return SCHEMA.equals(schema)&&expectedId.equals(id)&&expectedName.equals(name)&&expectedSize==size&&expectedSha.equals(sha)&&"committed".equals(status)&&isSha(hmac)&&safeEquals(receipt(token,expectedId,expectedName,expectedSize,expectedSha),hmac);
  }
  public static boolean deleteAllowed(boolean explicitMove,boolean receiptVerified,boolean cancelled,boolean persisted,boolean providerAllows,long expectedSize,String expectedSha,long actualSize,String actualSha){
    return explicitMove&&receiptVerified&&!cancelled&&persisted&&providerAllows&&expectedSize==actualSize&&isSha(expectedSha)&&safeEquals(expectedSha,actualSha);
  }
  public static boolean rebindAllowed(boolean explicitConfirmation,boolean completed,String oldEndpoint,String newEndpoint,String oldPin,String newPin){
    return explicitConfirmation&&!completed&&oldEndpoint!=null&&oldEndpoint.equals(newEndpoint)&&isSha(oldPin)&&isSha(newPin)&&!safeEquals(oldPin,newPin);
  }
  public static String endpoint(String ip,String port){
    // Only literal RFC1918 IPv4, no DNS resolution/redirect/WAN.
    if(ip==null||!ip.matches("[0-9]{1,3}(\\.[0-9]{1,3}){3}"))throw new IllegalArgumentException("Use IPv4 privado do PC.");
    String[] p=ip.split("\\.");int[] n=new int[4];for(int i=0;i<4;i++){n[i]=Integer.parseInt(p[i]);if(n[i]>255||!p[i].equals(Integer.toString(n[i])))throw new IllegalArgumentException("IPv4 inválido.");}
    if(!(n[0]==10||n[0]==172&&n[1]>=16&&n[1]<=31||n[0]==192&&n[1]==168))throw new IllegalArgumentException("Endereço fora da rede local privada.");
    int portNumber=Integer.parseInt(port);if(portNumber<1||portNumber>65535)throw new IllegalArgumentException("Porta inválida.");
    return "https://"+ip+":"+portNumber;
  }
  public static boolean validName(String name){return name!=null&&!name.isEmpty()&&name.length()<=240&&!name.equals(".")&&!name.equals("..")&&!name.endsWith(".")&&!name.endsWith(" ")&&!java.util.regex.Pattern.compile("[\\\\/:*?\"<>|\\p{Cntrl}]").matcher(name).find()&&!name.split("\\.",2)[0].matches("(?i)CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9]");}
  /** Dados do QR Code do PC: ponte://parear?v=1&ip=..&porta=..&pin=..&codigo=.. */
  public static final class Link {public final String ip,port,pin,code;Link(String i,String p,String f,String c){ip=i;port=p;pin=f;code=c;}}
  public static Link link(String text){
    String prefix=text!=null&&text.startsWith("ponte-publico://parear?") ? "ponte-publico://parear?" : "ponte://parear?";if(text==null||text.length()>400||!text.startsWith(prefix))throw new IllegalArgumentException("Este QR Code não é do PONTE Arquivos.");
    java.util.HashMap<String,String> q=new java.util.HashMap<>();
    for(String part:text.substring(prefix.length()).split("&")){int e=part.indexOf('=');if(e<1||q.put(part.substring(0,e),part.substring(e+1))!=null)throw new IllegalArgumentException("QR Code inválido.");}
    if(!"1".equals(q.get("v")))throw new IllegalArgumentException("QR Code de outra versão. Atualize os dois programas.");
    String pin=q.get("pin"),code=q.get("codigo"),port=q.get("porta");
    if(!isSha(pin)||code==null||!code.matches("[0-9]{8}")||port==null||!port.matches("[0-9]{1,5}"))throw new IllegalArgumentException("QR Code inválido.");
    endpoint(q.get("ip"),port);return new Link(q.get("ip"),port,pin,code);
  }
}
