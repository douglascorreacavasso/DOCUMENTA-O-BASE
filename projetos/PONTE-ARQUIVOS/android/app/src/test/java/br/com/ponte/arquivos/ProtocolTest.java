package br.com.ponte.arquivos;
import org.junit.Test;
import static org.junit.Assert.*;
public class ProtocolTest {
 @Test public void receiptCrossContract()throws Exception{
  String token="ponte-test-token",id="123e4567-e89b-42d3-a456-426614174000",name="arquivo.txt",sha="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad";
  String expected="7e08cd4f2079da66063424505e7f0e4adaa81076d20884fc3d6408b85fd56d92";
  assertEquals("YXJxdWl2by50eHQ",Protocol.nameB64(name));assertEquals(expected,Protocol.receipt(token,id,name,3,sha));
  assertFalse(Protocol.safeEquals(expected,Protocol.receipt(token,id,name,4,sha)));assertFalse(Protocol.safeEquals(expected,Protocol.receipt(token,id,"outro.txt",3,sha)));
 }
 @Test public void wrongReceiptAndDeletionGuard()throws Exception {
  String token="ponte-test-token",id="123e4567-e89b-42d3-a456-426614174000",name="arquivo.txt",sha="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",mac=Protocol.receipt(token,id,name,3,sha);
  assertTrue(Protocol.receiptMatches(token,id,name,3,sha,Protocol.SCHEMA,id,name,3,sha,"committed",mac));
  assertFalse(Protocol.receiptMatches(token,id,name,3,sha,Protocol.SCHEMA,id,name,3,sha,"pending",mac));
  assertFalse(Protocol.receiptMatches(token,id,name,3,sha,Protocol.SCHEMA,id,name,4,sha,"committed",mac));
  assertFalse(Protocol.receiptMatches(token,id,name,3,sha,Protocol.SCHEMA,"wrong",name,3,sha,"committed",mac));
  assertTrue(Protocol.deleteAllowed(true,true,false,true,true,3,sha,3,sha));
  assertFalse(Protocol.deleteAllowed(false,true,false,true,true,3,sha,3,sha));
  assertFalse(Protocol.deleteAllowed(true,false,false,true,true,3,sha,3,sha));
  assertFalse(Protocol.deleteAllowed(true,true,true,true,true,3,sha,3,sha));
  assertFalse(Protocol.deleteAllowed(true,true,false,false,true,3,sha,3,sha));
  assertFalse(Protocol.deleteAllowed(true,true,false,true,false,3,sha,3,sha));
  assertFalse(Protocol.deleteAllowed(true,true,false,true,true,3,sha,4,sha));
  assertFalse(Protocol.deleteAllowed(true,true,false,true,true,3,sha,3,"different"));
 }
 @Test public void rePairSameTransferUsesCurrentToken()throws Exception {
  String id="123e4567-e89b-42d3-a456-426614174000",name="arquivo.txt",sha="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad";
  String prior="ponte-test-token",current="ponte-test-token-new-after-restart",oldMac=Protocol.receipt(prior,id,name,3,sha),newMac=Protocol.receipt(current,id,name,3,sha);
  assertNotEquals(oldMac,newMac);
  assertTrue(Protocol.receiptMatches(current,id,name,3,sha,Protocol.SCHEMA,id,name,3,sha,"committed",newMac));
  assertFalse(Protocol.receiptMatches(current,id,name,3,sha,Protocol.SCHEMA,id,name,3,sha,"committed",oldMac));
  assertFalse(Protocol.receiptMatches(current,id,name,3,sha,Protocol.SCHEMA,"123e4567-e89b-42d3-a456-426614174001",name,3,sha,"committed",newMac));
 }
 @Test public void restartRequiresExplicitRebind() {
  String p="a".repeat(64),q="b".repeat(64),pc="https://192.168.1.10:8443";
  assertTrue(Protocol.rebindAllowed(true,false,pc,pc,p,q));
  assertFalse(Protocol.rebindAllowed(false,false,pc,pc,p,q));
  assertFalse(Protocol.rebindAllowed(true,true,pc,pc,p,q));
  assertFalse(Protocol.rebindAllowed(true,false,pc,"https://192.168.1.11:8443",p,q));
  assertFalse(Protocol.rebindAllowed(true,false,pc,pc,p,"invalid"));
  assertFalse(Protocol.rebindAllowed(true,false,pc,pc,p,p));
 }
 @Test public void lan(){assertEquals("https://192.168.1.10:8443",Protocol.endpoint("192.168.1.10","8443"));assertEquals("https://10.0.0.1:123",Protocol.endpoint("10.0.0.1","123"));}
 @Test public void wanReject(){for(String ip:new String[]{"8.8.8.8","127.0.0.1","example.org","192.168.001.1","172.32.0.1","192.168.1.256"})try{Protocol.endpoint(ip,"443");fail(ip);}catch(IllegalArgumentException good){}}
 @Test public void names(){assertTrue(Protocol.validName("foto á.jpg"));for(String name:new String[]{"../escape","CON.txt","NUL","a:b","a\\b","a/b",".","..","x.","x ","a"+(char)0+"b"})assertFalse(name,Protocol.validName(name));}
 @Test public void hash(){assertTrue(Protocol.isSha("ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"));assertFalse(Protocol.isSha("abc"));assertFalse(Protocol.safeEquals("abc","abd"));}
 @Test public void qrDoPc(){String pin="ab".repeat(32),ok="ponte://parear?v=1&ip=192.168.0.10&porta=8443&pin="+pin+"&codigo=01234567";
  Protocol.Link other=Protocol.link(ok.replace("ponte://","ponte-publico://"));assertEquals("192.168.0.10",other.ip);assertEquals("8443",other.port);
  Protocol.Link l=Protocol.link(ok);assertEquals("192.168.0.10",l.ip);assertEquals("8443",l.port);assertEquals(pin,l.pin);assertEquals("01234567",l.code);
  for(String bad:new String[]{null,"","https://exemplo.com",ok.replace("192.168.0.10","8.8.8.8"),ok.replace("v=1","v=2"),ok+"&ip=10.0.0.1",ok.replace("01234567","123"),ok.replace(pin,"zz"),ok.replace("&porta=8443","")})
   try{Protocol.link(bad);fail("aceitou "+bad);}catch(IllegalArgumentException expected){}
 }
}
