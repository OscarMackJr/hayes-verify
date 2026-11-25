# Phase 64 -- the 64-09 run re-classified under classifier R2 (plan 64-14, WR64-06, WR64-07)

Written by an agent (plan 64-14 Task 2, generator `64-14-recheck-gen.py`) from the scratch outputs named below;
every reading is copied from its file, nothing is retyped. It records readings and rules on nothing. No pytest, no
shard and no full-suite run happened: the 64-09 run's saved outputs were re-classified offline.

- Classifier R2: `64-WREG-CLASSIFY-R2.py.txt`, sha256 `fb71ea878f068c032388c0c6d4d1779f82473fbcfc20e5aa3693136051d8df47`, committed alone at C64-G3 `e36b1ccf7ac748ee455def8958c3865c6a5bf5de`.
- The committed classifier `64-WREG-CLASSIFY.py.txt` (sha256 `385fd18e5067c8bedcf9908b8855056c89527c07042e788b6cbab0c56ffdad5e`, pre-registered at F
  `2fa5dfca9df35b5c127096916c26a86df8adbafd`) is not edited; it stays the classifier of the 64-09 run.
- RUN64 = the 64-09 run's scratch directory (read only):
  `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64`.

## 1. Inputs (`64-14-inputs.py`, sha256 `3d6fc238ee057943b6ed65bfc61607b75db1f5f3f66ed6b24c0f081292ad4dcb`)

The 17 RUN64 files against the sha256 pre-registered in 64-14-PLAN.md:

```
OK  4ff5caf7e45f60b6f73217e9e86e6e6f5c4b2c0496820276074e4f09210b1022 64-09-class.txt
OK  7def5746f632110ebb58c2f4093ddefecf2f0f1198672c82ef58a2593728b726 64-09-shard-1.txt
OK  13e2d463951110b3ad98b00755fcf94ce5db3676dee471829cd014717515882d 64-09-shard-1-rerun.txt
OK  aec0b1262b5ac311605298d0ad9246efbdd32926a1834a3043162a59f2bab62a 64-09-shard-2.txt
OK  4c309c817c2bc64320310255e1d7415ad65c252a4b7ceaa91b32e961a100fc5a 64-09-shard-3.txt
OK  ba1a9caafacffda22744015e608ba50ae33663baf2f1707c91e3303c1427b0ba 64-09-shard-3-rerun.txt
OK  d72f7f47b43c0339f9834f7346ce91a4484735020f3de029f51dc0ad68dc70c6 64-09-shard-4.txt
OK  c6f40d955790bfae5cb042a8fdeb9a64a55372204194dd9cfd3ddee0ab0abee6 64-09-shard-5.txt
OK  55c17b8de0cce69839290d0b0cf3efb6d0cf0de5af10b75204b7c1cb12aef5d1 64-09-shard-6.txt
OK  42b6a00fe24ccd33cfad76ff10a99e57e05120c9f7b2e32812830bce64a26915 64-09-kp-1-rerun.txt
OK  45b8483738ff49e587c4bb1b74d71bf84e5caf421d3de096adb6a9416a388db1 64-09-kp-3-rerun.txt
OK  9091b69494f152482c495df4c496db609d003cc5904bc3d8f1637631e800b4f9 64-09-kp-1.txt
OK  6a00d14683f6dff6b01260e72bad9557f91c7e4eabe85638df3f6b03347d51a6 64-09-kp-2.txt
OK  2c3e057ea360de4e4cf62f1e5243921ada23e22ce4c75cac8754cd066df98a4d 64-09-kp-3.txt
OK  5c88239e5d7d7bc2b84dc867a37e7fb8b9f3b5f63d3db9b94c021cdef56c1f35 64-09-kp-4.txt
OK  212bca47fa6d49d415dd8542e59489b525410c60e49003cc69b641edd0435100 64-09-kp-5.txt
OK  7c71424baae8a85b124299285ebde4b28134c6b02a059fa774d6980414e6d0b2 64-09-kp-6.txt
INPUTS_OK
```

## 2. The committed classifier reproduces 64-09-class.txt

```
./.venv/Scripts/python.exe -B $PH64/64-WREG-CLASSIFY.py.txt --baseline $PH62/62-WREG-BASELINE-RUN.txt \
    --expected $PH64/64-WREG-EXPECTED.txt --shards RUN64/64-09-shard-{1..6}.txt \
    --rerun 1=RUN64/64-09-shard-1-rerun.txt --rerun-kp 1=RUN64/64-09-kp-1-rerun.txt \
    --rerun 3=RUN64/64-09-shard-3-rerun.txt --rerun-kp 3=RUN64/64-09-kp-3-rerun.txt > 64-14-orig.txt
```

Exit 1. `cmp 64-14-orig.txt RUN64/64-09-class.txt` exit 0: ORIG_IDENTICAL (64-14-orig.txt sha256 `4ff5caf7e45f60b6f73217e9e86e6e6f5c4b2c0496820276074e4f09210b1022`).

## 3. Strict Kernel-Power re-reads (`64-14-kp-strict.ps1`, sha256 `44a099662d56057dd93bf41516a71645fc7efef5c7575f815db4905c2e9af0f5`)

Invocation, as 64-09 invoked `64-09-kp.ps1`: `pwsh -NoProfile -File 64-14-kp-strict.ps1 <startLocal> <endLocal>
<outfile>`, with the window taken from the first line of `RUN64/64-09-kp-<w>.txt`. The script uses `-ErrorAction
Stop` (and `$ErrorActionPreference = 'Stop'`), never `SilentlyContinue`; `NoMatchingEventsFound` reads as
`read ok events 0`, any other error as `read failed <FullyQualifiedErrorId>`, and a log that no longer covers the
window as `read failed log-does-not-cover-window`. Pre-registered expectation: 1, 0, 0, 5, 0, 0, 0, 0.

The texts below are CR-stripped (the form the classifier reads); the raw files carry CRLF inside the
`Format-List` body. Raw sha256 and CR count per file:

- `64-14-kp-1.txt` sha256 `0976813110c008d205339fcdcf1412dd55004d36841ded854a7da82f092a4ad1`, CR 7
- `64-14-kp-1-rerun.txt` sha256 `33c5b70353bb9080cead3d18af385b080a5ccb17b9bd1173821afbf13636825f`, CR 0
- `64-14-kp-2.txt` sha256 `55e2ed76b8c5177c15586d6f43488c97d38b13ae7a004ad5e7c2b7d21c3212b5`, CR 0
- `64-14-kp-3.txt` sha256 `a4460541dbd3be7678ccbac98728ba9b0657ff6d5b37641cd1293abcee93449c`, CR 31
- `64-14-kp-3-rerun.txt` sha256 `e116dccc80621931b456ca9824b6f36595211fe30047238326012651f9865010`, CR 0
- `64-14-kp-4.txt` sha256 `20c13c326447b4106bdb740350e5b724a4a8446049e0d6100866c3a7e8cac8ce`, CR 0
- `64-14-kp-5.txt` sha256 `942bfae258cffdbe23983ff130f0978724f625b913545ae3ed5731dcd94dcc74`, CR 0
- `64-14-kp-6.txt` sha256 `695e327e8d3f9b6b21004b0ad0fed9071a1dc9637cad665ab0b1e09ae7a4af2a`, CR 0

### 1

```
window local 11/24/2026 22:23:30 .. 11/24/2026 22:31:50
oldest 2026-11-10T16:43:18.3687243-05:00
read ok events 1

TimeCreated : 11/24/2026 10:29:59 PM
Id          : 507
Message     : The system is exiting Modern Standby 
              
              Reason: Input Mouse.
```

### 1-rerun

```
window local 11/25/2026 01:09:24 .. 11/25/2026 01:16:58
oldest 2026-11-10T16:43:18.3687243-05:00
read ok events 0
```

### 2

```
window local 11/24/2026 22:32:37 .. 11/24/2026 22:59:56
oldest 2026-11-10T16:43:18.3687243-05:00
read ok events 0
```

### 3

```
window local 11/24/2026 23:00:39 .. 11/24/2026 23:47:17
oldest 2026-11-10T16:43:18.3687243-05:00
read ok events 5

TimeCreated : 11/24/2026 11:26:38 PM
Id          : 506
Message     : The system is entering Modern Standby 
              
              Reason: Idle Timeout.

TimeCreated : 11/24/2026 11:25:51 PM
Id          : 507
Message     : The system is exiting Modern Standby 
              
              Reason: Input Mouse.

TimeCreated : 11/24/2026 11:22:59 PM
Id          : 506
Message     : The system is entering Modern Standby 
              
              Reason: Idle Timeout.

TimeCreated : 11/24/2026 11:19:28 PM
Id          : 507
Message     : The system is exiting Modern Standby 
              
              Reason: Input Mouse.

TimeCreated : 11/24/2026 11:08:15 PM
Id          : 506
Message     : The system is entering Modern Standby 
              
              Reason: Idle Timeout.
```

### 3-rerun

```
window local 11/25/2026 01:17:16 .. 11/25/2026 02:04:24
oldest 2026-11-10T16:43:18.3687243-05:00
read ok events 0
```

### 4

```
window local 11/24/2026 23:47:55 .. 11/25/2026 00:12:00
oldest 2026-11-10T16:43:18.3687243-05:00
read ok events 0
```

### 5

```
window local 11/25/2026 00:12:23 .. 11/25/2026 00:29:59
oldest 2026-11-10T16:43:18.3687243-05:00
read ok events 0
```

### 6

```
window local 11/25/2026 00:30:22 .. 11/25/2026 01:08:58
oldest 2026-11-10T16:43:18.3687243-05:00
read ok events 0
```

## 4. Classifier R2 over the same outputs with the strict reads

```
./.venv/Scripts/python.exe -B $PH64/64-WREG-CLASSIFY-R2.py.txt --baseline $PH62/62-WREG-BASELINE-RUN.txt \
    --expected $PH64/64-WREG-EXPECTED.txt --shards RUN64/64-09-shard-{1..6}.txt \
    --shard-kp 1=RUN64/64-14-kp-1.txt ... --shard-kp 6=RUN64/64-14-kp-6.txt \
    --collected 57,1534,1622,1498,1305,3371 \
    --rerun 1=RUN64/64-09-shard-1-rerun.txt --rerun-kp 1=RUN64/64-14-kp-1-rerun.txt \
    --rerun 3=RUN64/64-09-shard-3-rerun.txt --rerun-kp 3=RUN64/64-14-kp-3-rerun.txt > 64-14-r2.txt
```

Exit 1; 64-14-r2.txt sha256 `d06f02115428a499c1f8e6608f02af17cde8fb99bbb9887d1deed6adeb0604da`. Its new INFO lines (Kernel-Power state, re-run
state, collected counts):

```
INFO KP shard-1 READ events 1
INFO KP shard-1 re-run READ events 0
INFO RERUN shard-1 clean
INFO COLLECTED shard-1 effective nodes 57 collected 57
INFO KP shard-2 READ events 0
INFO COLLECTED shard-2 effective nodes 1534 collected 1534
INFO KP shard-3 READ events 5
INFO KP shard-3 re-run READ events 0
INFO RERUN shard-3 clean
INFO COLLECTED shard-3 effective nodes 1622 collected 1622
INFO KP shard-4 READ events 0
INFO COLLECTED shard-4 effective nodes 1498 collected 1498
INFO KP shard-5 READ events 0
INFO COLLECTED shard-5 effective nodes 1305 collected 1305
INFO KP shard-6 READ events 0
INFO COLLECTED shard-6 effective nodes 3371 collected 3371
```

The last 3 lines of its output:

```
CLASS NO_BASELINE_PASS tests/test_v6_closing_packet.py::test_the_whole_packet_assessment_sweep_is_load_bearing PASSED
COUNTS CARRIED=0 KEEPOLD=2 ACCEPTED=92 NAMED=37 PRIOR=4 ASK_IF_RED=4 BASELINED=3267 NO_BASELINE_PASS=5973 NO_BASELINE_RED=7 NO_BASELINE_OTHER=1
FINDINGS 11
```

## 5. Compare (`64-14-compare.py`, sha256 `1e72de9b43dae5af7d54ac9a212f50ecea5ada81ced32a9df749e6b6cf2c6e80`)

```
SAME_FINDINGS (11 lines)
SAME_COUNTS
NEW_SIDS 0
LAST R2 'FINDINGS 11' 64-09 'FINDINGS 11'
```

## Conclusion

Under classifier R2 the 64-09 classification is unchanged (FINDINGS 11, the same 11 FINDING lines and nodes, the
same COUNTS, no `CLASS.kp_unread`, `CLASS.rerun_unjustified` or `CLASS.collected` finding), so the rulings in
64-WREG-RULINGS.md stand and no new full run is needed for WR64-06/07.
