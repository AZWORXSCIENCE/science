"""Mission 06 candidate: bounded AI-assisted reproduction from two pinned trees.

Usage: python reproduce.py /path/to/mathematics /path/to/physics
Requires Python 3.12+ and mpmath==1.3.0 for independent elliptic quadrature.
No network or repository writes. Report stdout as JSON.
"""
from pathlib import Path
import importlib.util
import json
import math
import sys
from itertools import product
from fractions import Fraction
import mpmath as mp

M, P = map(Path, sys.argv[1:])
mp.mp.dps = 60
results = []

def load(root, slug):
    spec = importlib.util.spec_from_file_location(slug, root / "concepts" / slug / "examples.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def equivalent(a, b, rel, abs_):
    if isinstance(b, bool): return a is b
    if isinstance(b, (list, tuple)):
        return isinstance(a, (list, tuple)) and len(a) == len(b) and all(equivalent(x, y, rel, abs_) for x, y in zip(a, b))
    if isinstance(b, dict):
        return isinstance(a, dict) and all(k in a and equivalent(a[k], v, rel, abs_) for k, v in b.items())
    if isinstance(b, (int, float)):
        return isinstance(a, (int, float)) and not isinstance(a, bool) and math.isfinite(a) and math.isclose(a,b,rel_tol=rel,abs_tol=abs_)
    return a == b

def check(cid, name, inputs, run, expected, basis, rel=1e-12, abs_=1e-14):
    try:
        actual=run()
        passed=equivalent(actual,expected,rel,abs_)
    except Exception as e:
        actual={"exception":type(e).__name__}
        passed=actual==expected
    results.append(dict(concept_id=cid,name=name,inputs=inputs,basis=basis,expected=expected,actual=actual,rel_tol=rel,abs_tol=abs_,status="PASS" if passed else "FAIL"))

def invalid(cid, name, inputs, run, basis):
    check(cid,name,inputs,run,{"exception":"ValueError"},basis)

# Each expected value is derived from an analytical identity, a constructed
# exact solution, exhaustive finite enumeration, or separate high-precision quadrature.
cid="math.algebra.linear-equations"; a=load(M,"linear-equations")
check(cid,"constructed_system",[2,3,7,4,-1,7],lambda:a.solve_linear_2x2(2,3,7,4,-1,7),{"status":"unique","solution":[2,1]},"Construct x=2,y=1 first and compute RHS.")
check(cid,"inconsistent_parallel",[2,3,7,4,6,15],lambda:a.solve_linear_2x2(2,3,7,4,6,15),{"status":"inconsistent","solution":None},"Second LHS is twice first; RHS differs.")
invalid(cid,"nonfinite_coefficient",["Infinity",1],lambda:a.solve_linear_1d(math.inf,1),"Nonfinite input outside domain.")

cid="math.functions.linear-functions"; a=load(M,"linear-functions")
check(cid,"constructed_affine",[-2,11,3,-9],lambda:a.linear_from_two_points(-2,11,3,-9),[-4,3],"Construct f(x)=-4x+3.")
check(cid,"constant_function",[2,7,-2,7],lambda:a.linear_from_two_points(2,7,-2,7),[0,7],"Equal outputs at distinct points.")
invalid(cid,"vertical_graph",[3,1,3,2],lambda:a.linear_from_two_points(3,1,3,2),"Vertical line is not an affine function of x.")

cid="math.geometry.vectors-2d"; a=load(M,"vectors-2d")
check(cid,"projection_horizontal",[[7,-3],[4,0]],lambda:a.vec_proj((7,-3),(4,0)),[7,0],"Projection onto horizontal axis removes y.")
check(cid,"antiparallel_angle",[[2,3],[-4,-6]],lambda:a.vec_angle((2,3),(-4,-6)),math.pi,"Opposite collinear directions.")
invalid(cid,"zero_direction",[[0,0],[1,2]],lambda:a.vec_angle((0,0),(1,2)),"Angle with zero vector undefined.")

cid="math.trigonometry.right-triangles"; a=load(M,"right-triangles")
check(cid,"scaled_pythagorean_triple",[5,12],lambda:a.trig_ratios_right_triangle(5,12),{"hypotenuse":13,"sin":5/13,"cos":12/13,"tan":5/12},"5²+12²=13².")
check(cid,"equilateral",[11,11,math.pi/3],lambda:a.law_of_cosines_side(11,11,math.pi/3),11,"Equilateral triangle.")
invalid(cid,"zero_angle",[1,2,0],lambda:a.law_of_cosines_side(1,2,0),"Degenerate triangle outside model.")

cid="math.calculus.derivative-intro"; a=load(M,"derivative-intro")
check(cid,"quadratic_derivative",{"f":"x²+3x","x":4,"h":1e-5},lambda:a.central_diff(lambda x:x*x+3*x,4,h=1e-5),11,"Symbolic derivative 2x+3.",rel=1e-9)
check(cid,"constant_derivative",{"f":"7","x":12},lambda:a.central_diff(lambda x:7,12),0,"Constant function derivative zero.")
invalid(cid,"unrepresentable_step",[1e18,1e-10],lambda:a.central_diff(lambda x:x,1e18,1e-10),"Samples round to the same floating-point value.")

cid="math.probability.discrete-intro"; a=load(M,"discrete-intro")
outcomes=list(product((0,1),repeat=8))
expected=sum(sum(o)==3 for o in outcomes)/len(outcomes)
check(cid,"exhaustive_coin_enumeration",[8,3,0.5],lambda:a.binomial_pmf(8,3,0.5),expected,"Enumerate all 256 equiprobable binary outcomes.")
check(cid,"certain_event",[1],lambda:a.validate_pmf([1]),True,"One outcome with probability one.")
invalid(cid,"out_of_range_probability",[1.1,-0.1],lambda:a.validate_pmf([1.1,-.1]),"Individual probabilities must belong to [0,1].")

cid="physics.measurement.si-units"; a=load(P,"si-units")
check(cid,"giga_to_milli",[2,"G","m"],lambda:a.convert_si_prefix(2,"G","m"),2e12,"Decimal definition: 10^9 / 10^-3.")
check(cid,"inverse_dimension",[[1,0,0,0,0,0,0],-1],lambda:a.dim_pow((1,0,0,0,0,0,0),-1),[-1,0,0,0,0,0,0],"Reciprocal length.")
invalid(cid,"unknown_prefix",[1,"not-a-prefix",""],lambda:a.convert_si_prefix(1,"not-a-prefix",""),"Unknown prefix is not in the supported SI prefix set.")

cid="physics.mechanics.uniform-motion"; a=load(P,"uniform-motion")
check(cid,"time_origin_shift",[30,-3,10,4],lambda:a.uniform_position_1d(30,-3,10,4),12,"Six seconds at -3 m/s from 30 m.")
check(cid,"meeting_constructed",[20,2,50,-3],lambda:a.rendezvous_time_1d(20,2,50,-3),{"status":"unique_meeting","t":6,"x":32},"Both constructed positions equal 32 at t=6.")
invalid(cid,"nonfinite_time",[0,1,"Infinity"],lambda:a.uniform_position_1d(0,1,math.inf),"Finite elapsed time required.")

cid="physics.mechanics.constant-acceleration"; a=load(P,"constant-acceleration")
check(cid,"integrated_velocity",[4,2,3,2],lambda:a.const_accel_state(4,2,3,2),[14,8],"Velocity 2 to 8; average 5 over 2 seconds gives displacement 10.")
check(cid,"zero_initial_velocity",[0,-4],lambda:a.stopping_distance(0,-4),0,"Already at rest.")
invalid(cid,"opposite_not_satisfied",[-2,-3],lambda:a.stopping_distance(-2,-3),"Acceleration in same negative direction cannot stop under constant acceleration.")

cid="physics.mechanics.newtons-second-law"; a=load(P,"newtons-second-law")
check(cid,"constructed_force",[15,-25,5],lambda:a.acceleration_2d(15,-25,5),[3,-5],"Choose acceleration (3,-5), multiply by mass.")
check(cid,"atwood_force_balance",[2,6,10],lambda:a.atwood_machine(2,6,10),[5,30],"T-20=2*5,60-T=6*5 gives T=30.")
invalid(cid,"negative_mass",[1,1,-1],lambda:a.acceleration_2d(1,1,-1),"Positive inertial mass required.")

cid="physics.mechanics.energy-conservation"; a=load(P,"energy-conservation")
check(cid,"conservative_conversion",[2,4,3,1,0,10],lambda:a.final_speed_energy(2,4,3,1,0,10),math.sqrt(56),"Initial K=16 J; lost U=40 J; final K=56 J at m=2.")
check(cid,"zero_speed_equal_levels",[2,0,3,3,0,10],lambda:a.final_speed_energy(2,0,3,3,0,10),0,"No change in potential or work.")
invalid(cid,"negative_speed",[2,-2,1,0],lambda:a.final_speed_energy(2,-2,1,0),"Speed is nonnegative.")

cid="physics.oscillations.simple-pendulum"; a=load(P,"simple-pendulum")
theta=mp.mpf("1.2");g=mp.mpf("9.8");L=mp.mpf("1.5");k=mp.sin(theta/2)
# Independent numerical quadrature of the defining elliptic integral, not AGM.
expected=float(4*mp.sqrt(L/g)*mp.quad(lambda x:1/mp.sqrt(1-k*k*mp.sin(x)**2),[0,mp.pi/2]))
check(cid,"nonlinear_quadrature",[1.5,1.2,9.8],lambda:a.pendulum_period_exact_agm(1.5,1.2,9.8),expected,"60-digit mpmath quadrature of the complete elliptic integral.")
check(cid,"zero_amplitude_limit",[4,0,10],lambda:a.pendulum_period_exact_agm(4,0,10),2*math.pi*math.sqrt(4/10),"Harmonic limit.")
invalid(cid,"nonpositive_gravity",[1,0],lambda:a.pendulum_period_small_angle(1,0),"Positive g needed for period.")

print(json.dumps({"mpmath":mp.__version__,"precision_decimal_digits":mp.mp.dps,"results":results},indent=2,allow_nan=False))
sys.exit(not all(r["status"]=="PASS" for r in results))
