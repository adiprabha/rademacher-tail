"""R4-G3b interface check: run an instrumented COPY of src/ext_round4/zero.cpp (original untouched).

The copy is generated in a scratch directory by one textual substitution on the line that invokes the conditional
certificate (logic unchanged: one extra call that only records statistics) plus a recorder and a final print.
Recorded over all boxes accepted by the conditional test:
  count, min a.v.l, max a.v.u, max c, the exact maximum of c^2/(W a.v.l) (= bound on c_*^2), histogram of the number
  of peeled steps m, how many boxes allow c_* > 3/10 (i.e. need G3.2), and the number of boxes in which some step
  upper bound of the box (a.r[i].u for any i, or P.cap for the unpeeled steps) exceeds c  [must be 0 for
  "c/W bounds EVERY residual step of the box"].

    python3 -m src.r4G3b_zero <scratch_dir>
"""
import hashlib
import os
import subprocess
import sys

SRC = os.path.join("src", "ext_round4", "zero.cpp")
OLD = "    if(a.v.u<=896 && 10000LL*sq(c)<=1156LL*a.v.l*W) { fourier++; return; }\n"
NEW = "    if(a.v.u<=896 && 10000LL*sq(c)<=1156LL*a.v.l*W) { fourier++; g3b_rec(a,c,m,P.cap); return; }\n"
REC = r'''
// ---- R4-G3b recorder (statistics only) ----
I g3b_n=0, g3b_minvl=1000000, g3b_maxvu=0, g3b_maxc=0, g3b_num=0, g3b_den=1, g3b_need62=0, g3b_bad=0, g3b_m[9]={};
void g3b_rec(const Box& a,int c,int m,int pcap) {
    g3b_n++;
    g3b_minvl=min<I>(g3b_minvl,a.v.l); g3b_maxvu=max<I>(g3b_maxvu,a.v.u); g3b_maxc=max<I>(g3b_maxc,c);
    I num=(I)c*c, den=(I)W*a.v.l;                     // c_*^2 <= num/den
    if(num*g3b_den>g3b_num*den) { g3b_num=num; g3b_den=den; }
    if(100*num>9*den) g3b_need62++;                    // bound on c_* exceeds 3/10
    bool bad = pcap>c;
    for(auto r:a.r) if(r.u>c) bad=true;
    if(bad) g3b_bad++;
    g3b_m[m]++;
}
'''
ANCHOR = "void cover(Box a) {\n"
TAIL_OLD = "    cout<<\"\\n\";\n}\n"
TAIL_NEW = ("    cout<<\"\\n\";\n"
            "    cout<<\"G3B accepted \"<<g3b_n<<\" min_vl \"<<g3b_minvl<<\" max_vu \"<<g3b_maxvu<<\" max_c \"<<g3b_maxc"
            "<<\" max_cstar2 \"<<g3b_num<<\"/\"<<g3b_den<<\" need_G32 \"<<g3b_need62<<\" step_bound_exceeds_c \"<<g3b_bad<<\" m_hist\";\n"
            "    for(auto n:g3b_m) cout<<\" \"<<n;\n"
            "    cout<<\"\\n\";\n}\n")


def main():
    out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    text = open(SRC).read()
    print("zero.cpp sha256", hashlib.sha256(text.encode()).hexdigest())
    assert text.count(OLD) == 1 and text.count(ANCHOR) == 1 and text.count(TAIL_OLD) == 1
    patched = text.replace(OLD, NEW).replace(ANCHOR, REC + ANCHOR).replace(TAIL_OLD, TAIL_NEW)
    cpp = os.path.join(out_dir, "r4G3b_zero_inst.cpp")
    exe = os.path.join(out_dir, "r4G3b_zero_inst")
    with open(cpp, "w") as f:
        f.write(patched)
    subprocess.run(["c++", "-std=c++17", "-O3", cpp, "-o", exe], check=True)
    res = subprocess.run([exe], capture_output=True, text=True, check=True)
    print(res.stdout.strip())
    line = [l for l in res.stdout.splitlines() if l.startswith("G3B")][0].split()
    d = {line[i]: line[i + 1] for i in range(1, 15, 2)}
    num, den = (int(x) for x in d["max_cstar2"].split("/"))
    W = 256
    ok = True
    checks = [
        ("original counters unchanged (conditional 3087)", "conditional 3087," in res.stdout and int(d["accepted"]) == 3087),
        ("max a.v.u <= 896 (v <= 7/2, s >= sqrt(2/7) > 7/20)", int(d["max_vu"]) <= 896 and 2 * 400 > 7 * 49),
        ("min a.v.l >= 64 (v >= 1/4 > 0, sigma > 0)", int(d["min_vl"]) >= 64),
        ("max c_*^2 bound = %d/%d <= 1156/10000 (c_* <= 17/50 < 347/1000)" % (num, den), 10000 * num <= 1156 * den),
        ("no accepted box has a step upper bound above c", int(d["step_bound_exceeds_c"]) == 0),
    ]
    for name, val in checks:
        print("CHECK %-75s %s" % (name, val))
        ok &= val
    print("boxes whose c_* bound exceeds 3/10 (G3.2 needed unless c_* happens to be smaller):", d["need_G32"], "of", d["accepted"])
    print("RESULT:", "interface conditions hold on every accepted box" if ok else "SEE ABOVE")


if __name__ == "__main__":
    main()
