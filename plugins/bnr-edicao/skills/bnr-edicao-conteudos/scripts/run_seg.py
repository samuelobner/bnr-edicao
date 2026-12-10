import sys, importlib

def go(name, a, b, out):
    sys.argv = ['run.py', name, 'none']
    import run
    run.render_seg(a, b, out)
