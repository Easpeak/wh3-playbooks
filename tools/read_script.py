"""Runs a campaign script of the game with harmless stand-ins, so its tables can be read. Needs `pip install lupa`."""
import re
import lupa

STUBS = r'''
noop = function() return nil end
callbacks = {}
is_table = function(x) return type(x) == "table" end
is_string = function(x) return type(x) == "string" end
is_number = function(x) return type(x) == "number" end
is_boolean = function(x) return type(x) == "boolean" end
is_function = function(x) return type(x) == "function" end
is_nil = function(x) return x == nil end
script_error = function(x) error(x) end
out = setmetatable({}, {__index = function() return noop end, __call = noop})
core = setmetatable({add_listener = function(self, name, ev, cond, f) callbacks[name] = f end}, {__index = function() return noop end})
cm = setmetatable({model = function() return {unit_size_multiplier = function() return 1 end} end}, {__index = function() return noop end})
common = setmetatable({}, {__index = function() return noop end})
events = setmetatable({}, {__index = function(t, k) t[k] = {} return t[k] end})
'''


def run(*paths, after="", stubs=""):
    lua = lupa.LuaRuntime(unpack_returned_tuples=True)
    lua.execute(STUBS + stubs)
    for p in paths:
        lua.execute(open(p, encoding="utf-8").read())
    if after:
        lua.execute(after)
    return lua


def py(t):
    if lupa.lua_type(t) != "table":
        return t
    k = list(t.keys())
    if k and all(isinstance(x, int) for x in k):
        return [py(t[i]) for i in sorted(k)]
    return {x: py(t[x]) for x in sorted(k, key=str)}  # Lua gives keys in a random order, two builds must be the same
