DATA_DIR=/workspace/data
RESULTS_DIR=/workspace/results

# 可视化：速度模型
sfgrey < $DATA_DIR/vel.rsf color=j mean=y scalebar=y title="velocity model" > $RESULTS_DIR/vel.vpl
vpconvert $RESULTS_DIR/vel.vpl $RESULTS_DIR/vel.png

# 1. 正演生成含早到静音的炮集
sfmshots csdgather=n fm=25 amp=1 dt=0.001 ns=10 ng=200 nt=1500 \
  sxbeg=5 szbeg=2 jsx=19 jsz=0 gxbeg=0 gzbeg=3 jgx=1 jgz=0 \
  mute=y vmute=1500 ntd=100 < $DATA_DIR/vel.rsf > $RESULTS_DIR/shots.rsf

# 可视化：炮集
sfgrey < $RESULTS_DIR/shots.rsf color=g title=shot label2= unit2= > $RESULTS_DIR/shots.vpl
vpconvert $RESULTS_DIR/shots.vpl $RESULTS_DIR/shots.png

# 2. 执行 LSRTM，同时输出 RTM 和 LSRTM 两幅结果
# stdin: shots.rsf -> stdout: lsimage.rsf；参数 imgrtm= 输出 RTM 图像
sflsprtm2d vel=$DATA_DIR/vel.rsf imgrtm=$RESULTS_DIR/imgrtm.rsf verb=y niter=3 testadj=0 < $RESULTS_DIR/shots.rsf > $RESULTS_DIR/lsimage.rsf

# 可视化：成像结果
sfgrey < $RESULTS_DIR/imgrtm.rsf title="RTM" > $RESULTS_DIR/imgrtm.vpl
vpconvert $RESULTS_DIR/imgrtm.vpl $RESULTS_DIR/imgrtm.png
sfgrey < $RESULTS_DIR/lsimage.rsf title="LSRTM" > $RESULTS_DIR/lsimage.vpl
vpconvert $RESULTS_DIR/lsimage.vpl $RESULTS_DIR/lsimage.png