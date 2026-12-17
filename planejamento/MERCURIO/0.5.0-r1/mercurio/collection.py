"""Opt-in, one-page HTTPS collection. No credentials, redirects, browser automation or private addresses."""
import http.client
import ipaddress
import socket
import ssl
import time
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser
from .engines import snapshot_import

AGENT = 'MercurioResearch/0.5'
MAX_BYTES = 8 * 1024 * 1024


def target(url):
    if not isinstance(url, str) or len(url) > 200 or any(ord(c) < 33 for c in url):
        raise ValueError('URL inválida (máximo 200 caracteres, sem espaços)')
    u = urlsplit(url)
    if u.scheme != 'https' or not u.hostname or u.username or u.password or u.fragment or u.query or u.port not in (None, 443):
        raise ValueError('Use HTTPS público, porta 443, sem credenciais, query ou fragmento')
    host = u.hostname.encode('idna').decode('ascii')
    if '.' not in host or host.endswith('.') or not all(c.isalnum() or c in '.-' for c in host):
        raise ValueError('Nome DNS público obrigatório')
    return host, u.path or '/'


def resolve_public(host):
    addresses = sorted({r[4][0] for r in socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)})
    if not addresses or any(not ipaddress.ip_address(a).is_global for a in addresses):
        raise ValueError('Endereço privado, reservado ou não global bloqueado')
    return addresses[0]


class PinnedHTTPS(http.client.HTTPSConnection):
    def __init__(self, host, address):
        super().__init__(host, 443, timeout=10, context=ssl.create_default_context())
        self.address = address

    def connect(self):
        raw = socket.create_connection((self.address, 443), self.timeout)
        try:
            self.sock = self._context.wrap_socket(raw, server_hostname=self.host)
        except BaseException:
            raw.close()
            raise


def fetch(host, path, limit, accepted):
    conn = PinnedHTTPS(host, resolve_public(host))
    try:
        conn.request('GET', path, headers={'User-Agent': AGENT, 'Accept-Encoding': 'identity', 'Connection': 'close'})
        res = conn.getresponse()
        if res.status == 404:
            return 404, ''
        if res.status != 200:
            raise ValueError(f'HTTP {res.status}: nenhuma alteração registrada; sem redirecionamentos')
        if res.headers.get_content_type() not in accepted or res.headers.get('Content-Encoding', 'identity').lower() != 'identity':
            raise ValueError('Tipo de conteúdo ou compressão não aceitos')
        deadline = time.monotonic() + 20
        chunks = []
        size = 0
        while True:
            if time.monotonic() > deadline:
                raise ValueError('Tempo de coleta excedido')
            part = res.read1(min(65536, limit + 1 - size))
            if not part: break
            size += len(part)
            if size > limit: raise ValueError('Resposta excede limite')
            chunks.append(part)
        return 200, b''.join(chunks).decode(res.headers.get_content_charset() or 'utf-8', errors='strict')
    finally:
        conn.close()


def collect(store, url, *, authorized=False, demo=False, fetcher=fetch, sleeper=time.sleep):
    if authorized is not True:
        raise ValueError('Confirme autorização e termos da fonte antes de coletar')
    host, path = target(url)
    canonical = 'https://' + host + path
    if len(canonical) > 200: raise ValueError('URL acima do limite')
    status, robots = fetcher(host, '/robots.txt', 512 * 1024, ('text/plain',))
    delay = 2
    if status == 200:
        parser = RobotFileParser(); parser.parse(robots.splitlines())
        if not parser.can_fetch(AGENT, canonical): raise ValueError('robots.txt não permite a coleta')
        rate = parser.request_rate(AGENT)
        delay = max(delay, parser.crawl_delay(AGENT) or 0, rate.seconds / rate.requests if rate and rate.requests else 0)
    elif status != 404:
        raise ValueError('Não foi possível verificar robots.txt')
    if delay > 60: raise ValueError('Intervalo exigido pela fonte excede 60 s; coleta manual não realizada')
    sleeper(delay)
    status, html = fetcher(host, path, MAX_BYTES, ('text/html', 'application/xhtml+xml'))
    if status != 200: raise ValueError('Página não disponível; catálogo preservado')
    return snapshot_import(store, canonical, html, demo)
