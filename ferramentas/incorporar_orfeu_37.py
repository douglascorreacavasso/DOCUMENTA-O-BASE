from pathlib import Path
from docx import Document
from docx.shared import Pt
from zipfile import ZipFile
import hashlib
p=Path("37 - ORFEU.docx")
d=Document(p)
original=[x.text for x in d.paragraphs]
marker="Atualização técnica — Mesa SMR / ASMR e rodada 1/5 (17/12/2026)"
assert not any(marker in x for x in original)
with ZipFile(p) as z: media={n:hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if n.startswith("word/media/")}
d.add_page_break()
d.add_heading(marker,level=1)
d.add_paragraph("Bancada independente de design sonoro local. SMR designa aqui uma faixa de frequência de diferença acústica; ASMR designa produção de texturas. O áudio não mede EEG, não comprova efeitos terapêuticos e não substitui cuidados de saúde.")
d.add_heading("Recursos da bancada",level=2)
for line in [
    "Binaural, monaural, isocrônico e texturas; portadora 80–1000 Hz e diferença 0,5–45 Hz. Presets Delta, Theta, Alpha, SMR, Beta e Gamma.",
    "Ruídos branco, rosa e marrom aproximados; dois recortes do acervo, ganho e panorama. Duração de 3–180 s; fades; teto de pico de amostra; WAV float32 estéreo a 48 kHz.",
    "Sessão persistente, exportação JSON e envio à Biblioteca e ao Arranjador.",
    "V2 candidata: timeline de até 32 pontos de portadora e diferença, interpolação linear e fase contínua. Gráfico de configuração, não EEG.",
    "Pendentes: gravação ASMR, HRTF, automação de ganho/pan, timeline multifaixa, análise espectral e homologação perceptiva."
]:d.add_paragraph(line,style="Normal")
d.add_heading("Proteção e portabilidade",level=2)
d.add_paragraph("13A: 118 testes gerais e 45 por sistema (Windows, Linux e macOS) aprovados. A limpeza de cache não apaga áudio; backup verifica SHA-256 e lixeira é reversível.")
d.add_paragraph("13B candidata: restauração gráfica em pasta isolada, cópia original verificável e cópia migrada de configurações e arranjos. Não substitui a instalação ativa. Backups sem manifesto não têm hash histórico verificável.")
d.add_paragraph("14 candidata: caminhos relativos e configurações por ambiente para ACE-Step, XTTS, GEP e aud_base, seleção de Python de venv por plataforma e navegador. Homologação de inferência neural real pendente.")
d.add_paragraph("Referência de código: github.com/douglascorreacavasso/ORFEU/commit/794f5e8ebe5c64993f932af7ac69b67fd90ae47e")
d.add_paragraph("Relatório da 13A: github.com/douglascorreacavasso/ORFEU/actions/runs/50115102804 e 50115102846. V2 e rodadas 13B/14 devem ser confirmadas na CI correspondente.")
d.save(p)
r=Document(p);assert [x.text for x in r.paragraphs][:len(original)]==original
with ZipFile(p) as z:
    assert z.testzip() is None
    assert all(hashlib.sha256(z.read(n)).hexdigest()==h for n,h in media.items())
print("Parágrafos originais preservados:",len(original),"mídias preservadas:",len(media),"SHA256:",hashlib.sha256(p.read_bytes()).hexdigest())
