"""Destroy during a queued frame must not use cleared drawing cache entries."""
from pathlib import Path
from lupa import LuaRuntime

src=(Path(__file__).resolve().parents[1]/'insui.lua').read_text(encoding='utf-8-sig')
lua=LuaRuntime(unpack_returned_tuples=True)
a=src.index('local Pool =')
b=src.index('\nlocal function DrawRect',a)
d=src.index('function InsUi:Destroy()')
e=src.index('\nend',d)+len('\nend')
fixture="""
State={Alive=true,AutoSave=false,Tabs={}}
Fix={HelperDestroy=function() end,SetOpen=function() end,DropPictures=function() end}
InsUi={}
LibName='test'
Drawing={new=function()
 return {Visible=false,Remove=function(self) self.removed=true end}
end}
setrobloxinput=function() end
"""
api=lua.eval('load')(fixture+src[a:b]+'\n'+src[d:e]+"""
local obj=Take('Line')
ResetFrame()
InsUi:Destroy()
HideUnused()
assert(obj.removed)
assert(Made.Line==0 and Used.Line==0)
InsUi:Destroy()
assert(State.Alive==false)
return true
""")
assert api()
print('PASS: queued hide after destroy, pool counters reset, repeated destroy safe')
