# test.py
import sys
print("Python path:")
print(sys.path)

print("\nTrying imports:")
try:
    import cadquery
    print("CadQuery location:", cadquery.__file__)
except Exception as e:
    print("CadQuery error:", e)

try:
    import katalyst_core
    print("Katalyst location:", katalyst_core.__file__) 
except Exception as e:
    print("Katalyst error:", e)