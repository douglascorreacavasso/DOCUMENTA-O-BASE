package br.com.ponte.arquivos;
import java.nio.file.*;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import org.json.*;
public final class InterOpClient {
 static final String COPY="123e4567-e89b-42d3-a456-426614174000",MOVE="123e4567-e89b-42d3-a456-426614174001",BAD="123e4567-e89b-42d3-a456-426614174002";
 static final String CN="copiar-fixture.txt",MN="mover-fixture.txt",BN="erro-fixture.txt";
 static void check(boolean x,String why)throws Exception{if(!x)throw new Exception(why);}
 static String sha(Path p)throws Exception{return Protocol.hex(MessageDigest.getInstance("SHA-256").digest(Files.readAllBytes(p)));}
 static JSONObject send(PinnedClient c,String id,String name,Path path,String hash)throws Exception{
  try(InputStream in=Files.newInputStream(path)){return c.upload(id,name,Files.size(path),hash,in,(n,t)->{});}
 }
 static boolean fails(Throwing action,String expected) {
  try {action.run();return false;}catch(Exception e){return expected==null||e.getMessage()!=null&&e.getMessage().contains(expected);}
 }
 interface Throwing{void run()throws Exception;}
 public static void main(String[] args)throws Exception {
  JSONObject input=new JSONObject(new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8)).readLine());
  String endpoint=input.getString("endpoint"),pin=input.getString("pin"),code=input.getString("code"),phase=input.getString("phase");
  // Test-only construction: loopback URL supplied by orchestrator; Android production UI restricts Protocol.endpoint to RFC1918.
  check(endpoint.startsWith("https://127.0.0.1:"),"not loopback");
  PinnedClient c=new PinnedClient(endpoint,pin);
  Path src=Paths.get(input.getString("source_dir")),cop=src.resolve("copiar.data"),mov=src.resolve("mover.data"),bad=src.resolve("erro.data");
  JSONObject report=new JSONObject().put("phase",phase);
  if("initial".equals(phase)){
   PinnedClient wrong=new PinnedClient(endpoint,"0".repeat(64));
   check(fails(()->wrong.pair(code),null),"wrong pin accepted");report.put("wrong_pin_rejected",true);
  }
  c.pair(code);
  if("initial".equals(phase)){
   String sh=sha(cop);long n=Files.size(cop);
   JSONObject rec=send(c,COPY,CN,cop,sh);
   check(c.verify(rec,COPY,CN,n,sh),"copy receipt");check(Files.exists(cop),"copy removed source");
   report.put("copy_receipt_verified",true);report.put("copy_preserved_source",true);
   JSONObject get=c.getReceipt(COPY);check(c.verify(get,COPY,CN,n,sh),"GET receipt");
   JSONObject repeat=send(c,COPY,CN,cop,sh);check(c.verify(repeat,COPY,CN,n,sh),"same UUID retry");report.put("retry_same_uuid",true);
   String hm=sha(mov);long nm=Files.size(mov);
   JSONObject r=send(c,MOVE,MN,mov,hm);boolean verified=c.verify(r,MOVE,MN,nm,hm);
   check(Protocol.deleteAllowed(true,verified,false,true,true,nm,hm,Files.size(mov),sha(mov)),"move guard failed");
   Files.delete(mov);check(!Files.exists(mov),"move fixture not removed");report.put("move_receipt_then_fixture_deleted",true);
   String hb=sha(bad);long nb=Files.size(bad);
   check(fails(()->send(c,BAD,BN,bad,"0".repeat(64)),"HTTP 422"),"bad hash accepted");c.cancel();
   check(Files.exists(bad),"bad hash original removed");report.put("bad_hash_rejected_original_kept",true);
   check(!Protocol.deleteAllowed(true,false,false,true,true,nb,hb,nb,hb),"bad receipt allows move");
   check(!Protocol.deleteAllowed(true,true,false,true,true,nb,hb,nb,"0".repeat(64)),"source changed allows move");
   report.put("bad_receipt_or_mutated_source_blocks_delete",true);
   check(fails(()->new PinnedClient(endpoint,pin).pair(code),"HTTP 401"),"pair code re-used");report.put("code_one_use",true);
   // Returned only through captured pipe to orchestrator; redacted from CI report.
   report.put("_old_receipt",get);
  } else if("restart".equals(phase)){
   String sh=sha(cop);long n=Files.size(cop);JSONObject old=input.getJSONObject("old_receipt");
   JSONObject rec=c.getReceipt(COPY);check(c.verify(rec,COPY,CN,n,sh),"restart receipt current token");
   check(!c.verify(old,COPY,CN,n,sh),"old token receipt accepted");
   check(Files.exists(cop),"copy source changed");
   report.put("restart_same_uuid_current_hmac",true);report.put("old_receipt_rejected",true);
   String oldEndpoint=input.getString("old_endpoint"),oldPin=input.getString("old_pin");
   check(Protocol.rebindAllowed(true,false,oldEndpoint,oldEndpoint,oldPin,pin),"manual rebind same endpoint fails");
   check(!Protocol.rebindAllowed(false,false,oldEndpoint,oldEndpoint,oldPin,pin),"automatic rebind allowed");
   report.put("manual_same_endpoint_rebind_guard",true);report.put("actual_restart_same_endpoint",endpoint.equals(oldEndpoint));
  } else if("corrupt".equals(phase)){
   check(fails(()->c.getReceipt(COPY),"HTTP 409"),"corrupt dest receipt accepted");
   check(Files.exists(cop),"corruption deleted source");report.put("dest_corruption_rejected_original_kept",true);
  }else throw new Exception("unknown phase");
  System.out.println(report.toString());c.cancel();
 }
}