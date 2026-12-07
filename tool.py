import shutil
def run(a):
 t,u,f=shutil.disk_usage(a[0] if a else "."); return dict(total=t,used=u,free=f)

if __name__ == "__main__":
 import argparse,json
 p=argparse.ArgumentParser(description='Análise de espaço em disco')
 p.add_argument("args",nargs="*")
 print(json.dumps(run(p.parse_args().args),ensure_ascii=False,indent=2,default=str))
