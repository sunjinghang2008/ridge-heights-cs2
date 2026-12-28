"""Run with Blender in a new background session. See README.md."""
import sys
from pathlib import Path
dir_=Path(__file__).resolve().parent
def runfile(name):
    f=dir_/(name+'.py')
    if not f.is_file():
        raise FileNotFoundError(f)
    print('TASK /',name,flush=True)
    exec(compile(f.read_text('utf-8-sig'),str(f),'exec'),globals())
runfile('studio')
runfile('inputs')
runfile('materials')
runfile('bridge')
runfile('tower')
runfile('crown')
runfile('portico')
runfile('orient')
runfile('qiwu')
place_qiwu()
runfile('links')
runfile('atmos')
runfile('yard')
runfile('center')
runfile('tribune')
runfile('houses')
runfile('plaza')
runfile('polish')
runfile('grove')
runfile('light14')
runfile('light15')
runfile('horizon15')
runfile('shoot15')
print('FINISHED',flush=True)
