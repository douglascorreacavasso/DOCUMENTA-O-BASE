"""PRISMA R10 Windows local NTFS primitives, process-termination scope only."""
import ctypes as C
from ctypes import wintypes as W
from pathlib import Path
from contextlib import contextmanager
from functools import lru_cache
import os, stat, time
if os.name != 'nt':
    raise ImportError('Windows-only backend')
K=C.WinDLL('kernel32',use_last_error=True)
A=C.WinDLL('advapi32',use_last_error=True)
P=C.c_void_p
PP=C.POINTER(P)
D=W.DWORD
PD=C.POINTER(D)
BOOL=W.BOOL
H=W.HANDLE
INVALID=C.c_void_p(-1).value
ERROR_ALREADY_EXISTS=183
ERROR_LOCK_VIOLATION=33
REPARSE=0x400
DIRECTORY=0x10
FILE_TYPE_DISK=1
SE_DACL_PROTECTED=0x1000
OWNER_DACL=0x5
SE_FILE_OBJECT=1
FILE_ATTRIBUTE_NORMAL=0x80
FILE_FLAG_OPEN_REPARSE_POINT=0x00200000
class Unsafe(RuntimeError):pass
class Busy(RuntimeError):pass
class SA(C.Structure):
    _fields_=[('nLength',D),('lpSecurityDescriptor',P),('bInheritHandle',BOOL)]
class ACL(C.Structure):
    _fields_=[('revision',C.c_ubyte),('reserved',C.c_ubyte),('size',W.WORD),('count',W.WORD),('reserved2',W.WORD)]
class INFO(C.Structure):
    _fields_=[('attrs',D),('creation',W.FILETIME),('access',W.FILETIME),('write',W.FILETIME),('volume',D),('size_hi',D),('size_lo',D),('links',D),('index_hi',D),('index_lo',D)]
def api(lib,name,restype,*args):
    f=getattr(lib,name);f.argtypes=list(args);f.restype=restype;return f
close=api(K,'CloseHandle',BOOL,H)
free=api(K,'LocalFree',P,P)
open_token=api(A,'OpenProcessToken',BOOL,H,D,C.POINTER(H))
get_process=api(K,'GetCurrentProcess',H)
token_info=api(A,'GetTokenInformation',BOOL,H,D,P,D,PD)
sid_string=api(A,'ConvertSidToStringSidW',BOOL,P,C.POINTER(W.LPWSTR))
sddl=api(A,'ConvertStringSecurityDescriptorToSecurityDescriptorW',BOOL,W.LPCWSTR,D,PP,PD)
get_named=api(A,'GetNamedSecurityInfoW',D,W.LPCWSTR,D,D,PP,PP,PP,PP,PP)
get_control=api(A,'GetSecurityDescriptorControl',BOOL,P,C.POINTER(W.WORD),PD)
get_ace=api(A,'GetAce',BOOL,P,D,PP)
create_dir=api(K,'CreateDirectoryW',BOOL,W.LPCWSTR,C.POINTER(SA))
create_file=api(K,'CreateFileW',H,W.LPCWSTR,D,D,P,D,D,H)
get_type=api(K,'GetFileType',D,H)
get_info=api(K,'GetFileInformationByHandle',BOOL,H,C.POINTER(INFO))
lock_bytes=api(K,'LockFile',BOOL,H,D,D,D,D)
unlock_bytes=api(K,'UnlockFile',BOOL,H,D,D,D,D)
move_file=api(K,'MoveFileW',BOOL,W.LPCWSTR,W.LPCWSTR)
get_drive_type=api(K,'GetDriveTypeW',D,W.LPCWSTR)
get_volume=api(K,'GetVolumeInformationW',BOOL,W.LPCWSTR,W.LPWSTR,D,PD,PD,PD,W.LPWSTR,D)
def failure():
    return C.WinError(C.get_last_error())
def sid_text(sid):
    out=W.LPWSTR()
    if not sid_string(sid,C.byref(out)):raise failure()
    try:return out.value
    finally:free(C.cast(out,P))
@lru_cache(maxsize=1)
def current_sid():
    token=H()
    if not open_token(get_process(),0x0008,C.byref(token)):raise failure() # TOKEN_QUERY
    try:
        n=D()
        if token_info(token,1,None,0,C.byref(n)) or C.get_last_error()!=122 or n.value==0:raise Unsafe('Token user size unavailable')
        buf=C.create_string_buffer(n.value)
        if not token_info(token,1,buf,n,C.byref(n)):raise failure()
        return sid_text(C.cast(buf,PP)[0]) # TOKEN_USER begins with SID pointer
    finally:close(token)
def plain(st):
    return not bool(getattr(st,'st_file_attributes',REPARSE)&REPARSE)
def local_parent(path):
    # Trust a privately configured parent; refuse reparse ancestors, network mounts,
    # alternate streams, relative paths, and non-NTFS volumes. No ACL migration.
    path=Path(path)
    if not path.is_absolute() or len(path.drive)!=2 or path.drive[1]!=':' or any(':' in x or x.endswith((' ','.')) or x=='..' for x in path.parts[1:]):
        raise Unsafe('Only ordinary local absolute paths supported')
    if get_drive_type(path.anchor)!=3:raise Unsafe('Fixed local volume required')
    fs=C.create_unicode_buffer(32)
    if not get_volume(path.anchor,None,0,None,None,None,fs,len(fs)):raise failure()
    if fs.value.upper()!='NTFS':raise Unsafe('NTFS required')
    for p in path.parents:
        st=p.lstat()
        if not plain(st) or not stat.S_ISDIR(st.st_mode):raise Unsafe('Unsafe ancestor')
def private(path,protected=False):
    st=Path(path).lstat()
    if not plain(st):raise Unsafe('Reparse object refused')
    owner=P();dacl=P();desc=P()
    rc=get_named(str(path),SE_FILE_OBJECT,OWNER_DACL,C.byref(owner),None,C.byref(dacl),None,C.byref(desc))
    if rc:raise C.WinError(rc)
    try:
        allowed={current_sid(),'S-1-5-18','S-1-5-32-544'}
        control=W.WORD();revision=D()
        if not owner or not dacl or not get_control(desc,C.byref(control),C.byref(revision)):raise Unsafe('Missing owner or DACL')
        if protected and not control.value&SE_DACL_PROTECTED:raise Unsafe('Root DACL must be protected')
        if sid_text(owner) not in allowed:raise Unsafe('Unexpected security owner')
        acl=C.cast(dacl,C.POINTER(ACL)).contents
        if acl.count==0:raise Unsafe('Empty access ACL')
        # Conservative allowlist: simple grant ACEs only, no broad groups or
        # unknown object/callback ACEs. Fail closed rather than interpret denies.
        current_grant=False
        for i in range(acl.count):
            ace=P()
            if not get_ace(dacl,i,C.byref(ace)) or not ace:raise Unsafe('Cannot inspect ACE')
            header=(C.c_ubyte*4).from_address(ace.value)
            size=int(header[2])+(int(header[3])<<8)
            if header[0]!=0 or size<20:raise Unsafe('Unsupported ACE')
            sid=sid_text(P(ace.value+8))
            if sid not in allowed:raise Unsafe('Unexpected ACL trustee')
            if sid==current_sid() and not header[1]&0x08:current_grant=True
        if not current_grant:raise Unsafe('Current user grant required')
    finally:free(desc)
def create_private_directory(path,allow_existing=False):
    path=Path(path);local_parent(path)
    # Parent is a trusted local configuration; inspect it before creation.
    private(path.parent)
    user=current_sid();desc=P()
    sec='O:'+user+'D:P(A;OICI;FA;;;'+user+')(A;OICI;FA;;;SY)(A;OICI;FA;;;BA)'
    if not sddl(sec,1,C.byref(desc),None):raise failure()
    try:
        attrs=SA(C.sizeof(SA),desc,False)
        if not create_dir(str(path),C.byref(attrs)):
            error=C.get_last_error()
            if not allow_existing or error!=ERROR_ALREADY_EXISTS:raise C.WinError(error)
    finally:free(desc)
    st=path.lstat()
    if not stat.S_ISDIR(st.st_mode) or not plain(st):raise Unsafe('Root is not a plain directory')
    private(path,protected=True)
def make_root(path):
    create_private_directory(path,allow_existing=True)
def checked_lock_info(handle):
    if get_type(handle)!=FILE_TYPE_DISK:raise Unsafe('Lock is not a disk file')
    i=INFO()
    if not get_info(handle,C.byref(i)):raise failure()
    if i.attrs&(REPARSE|DIRECTORY) or i.links!=1 or i.size_hi or i.size_lo:raise Unsafe('Unsafe lock file')
    return (i.volume,i.index_hi,i.index_lo)
def open_lock(path):
    # Share read/write, NOT delete. OPEN_ALWAYS never truncates evidence.
    h=create_file(str(path),0xc0000000,0x3,None,4,FILE_ATTRIBUTE_NORMAL|FILE_FLAG_OPEN_REPARSE_POINT,None)
    if h==INVALID or h is None:raise failure()
    return h
@contextmanager
def lock(path,limit):
    h=open_lock(path);held=False
    try:
        ident=checked_lock_info(h);private(path);deadline=time.monotonic()+limit
        while not lock_bytes(h,0,0,1,0):
            if C.get_last_error()!=ERROR_LOCK_VIOLATION:raise failure()
            if time.monotonic()>deadline:raise Busy('Cache lock busy')
            time.sleep(.05)
        held=True
        # No sharing of DELETE on either handle. Reopen and verify exact ID.
        check=open_lock(path)
        try:
            if checked_lock_info(check)!=ident:raise Unsafe('Lock identity changed')
            private(path)
        finally:close(check)
        yield
    finally:
        if held:unlock_bytes(h,0,0,1,0)
        close(h)
def rename_no_replace(source,dest):
    # MoveFileW fails when target exists. Same parent, same-volume dir rename;
    # no copy, overwrite, delayed work, or fallback.
    if Path(source).parent!=Path(dest).parent:raise Unsafe('Rename must stay in one directory')
    if not move_file(str(source),str(dest)):raise failure()
def checkpoint_directory(path):
    # No Windows directory fsync guarantee is claimed; file data is flushed by
    # the unchanged R9 write_new. This checkpoint validates the private dir and
    # is a process-termination test hook, NOT a power-loss durability promise.
    st=Path(path).lstat()
    if not plain(st) or not stat.S_ISDIR(st.st_mode):raise Unsafe('Invalid directory')
    private(path)
