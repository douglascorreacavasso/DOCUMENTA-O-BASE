package br.com.ponte.arquivos;

import android.content.*;
import android.database.Cursor;
import android.database.SQLException;
import android.database.sqlite.*;
import android.net.Uri;
import java.util.*;
import org.json.*;

/** Fila de envio gravada por arquivo, para aguentar milhares de itens sem regravar tudo a cada passo. */
final class Fila extends SQLiteOpenHelper {
  static final class Job {
    final String id; final Uri uri; final String name; final boolean move;
    volatile String sha = "", state = "Na fila", endpoint = "", fingerprint = ""; volatile long size = -1;
    Job(String id, Uri uri, String name, boolean move) { this.id = id; this.uri = uri; this.name = name; this.move = move; }
    boolean done() { return state.equals("Copiado") || state.equals("Movido") || state.equals("Recebido; original já ausente"); }
  }

  private final Context context;
  Fila(Context c) { super(c, "fila.db", null, 1); context = c; }

  @Override public void onCreate(SQLiteDatabase db) {
    db.execSQL("CREATE TABLE fila(id TEXT PRIMARY KEY, uri TEXT NOT NULL, name TEXT NOT NULL, move INTEGER NOT NULL, sha TEXT NOT NULL, size INTEGER NOT NULL, state TEXT NOT NULL, endpoint TEXT NOT NULL, fingerprint TEXT NOT NULL)");
    // Traz a fila da versão 0.1.0, que ficava em um único texto.
    try {
      SharedPreferences old = context.getSharedPreferences("queue", Context.MODE_PRIVATE);
      JSONArray a = new JSONArray(old.getString("jobs", "[]"));
      for (int i = 0; i < a.length(); i++) {
        JSONObject j = a.getJSONObject(i);
        Job x = new Job(j.getString("id"), Uri.parse(j.getString("uri")), j.getString("name"), j.getBoolean("move"));
        x.sha = j.optString("sha"); x.size = j.optLong("size", -1); x.state = j.optString("state", "Na fila"); x.endpoint = j.optString("endpoint"); x.fingerprint = j.optString("fingerprint");
        db.insertWithOnConflict("fila", null, values(x), SQLiteDatabase.CONFLICT_IGNORE);
      }
    } catch (JSONException ignored) { /* fila antiga ilegível: os originais continuam no celular */ }
  }
  @Override public void onUpgrade(SQLiteDatabase db, int from, int to) {}

  private static ContentValues values(Job j) {
    ContentValues v = new ContentValues();
    v.put("id", j.id); v.put("uri", j.uri.toString()); v.put("name", j.name); v.put("move", j.move ? 1 : 0); v.put("sha", j.sha); v.put("size", j.size); v.put("state", j.state); v.put("endpoint", j.endpoint); v.put("fingerprint", j.fingerprint);
    return v;
  }

  /** Grava tudo ou nada. */
  synchronized boolean save(Collection<Job> jobs) {
    try {
      SQLiteDatabase db = getWritableDatabase(); db.beginTransaction();
      try { for (Job j : jobs) if (db.insertWithOnConflict("fila", null, values(j), SQLiteDatabase.CONFLICT_REPLACE) < 0) return false; db.setTransactionSuccessful(); }
      finally { db.endTransaction(); }
      return true;
    } catch (SQLException e) { return false; }
  }

  synchronized boolean removeDone(Collection<Job> done) {
    try {
      SQLiteDatabase db = getWritableDatabase(); db.beginTransaction();
      try { for (Job j : done) db.delete("fila", "id=?", new String[]{j.id}); db.setTransactionSuccessful(); }
      finally { db.endTransaction(); }
      return true;
    } catch (SQLException e) { return false; }
  }

  synchronized List<Job> load() {
    List<Job> out = new ArrayList<>();
    try (Cursor c = getWritableDatabase().rawQuery("SELECT id,uri,name,move,sha,size,state,endpoint,fingerprint FROM fila ORDER BY rowid", null)) {
      while (c.moveToNext()) {
        Job j = new Job(c.getString(0), Uri.parse(c.getString(1)), c.getString(2), c.getInt(3) != 0);
        j.sha = c.getString(4); j.size = c.getLong(5); j.state = c.getString(6); j.endpoint = c.getString(7); j.fingerprint = c.getString(8);
        if (!j.done()) j.state = "Pendente: leia o QR Code e repita";
        out.add(j);
      }
    } catch (SQLException ignored) { /* save() bloqueia o envio se o banco não gravar */ }
    return out;
  }
}
