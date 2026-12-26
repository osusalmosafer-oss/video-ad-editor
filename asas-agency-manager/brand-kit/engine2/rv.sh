# rv.sh NN : مراجعة وورقة موحدة fb/rNN.png (تُبنى من الملف الحالي فقط)
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad; rm -f kit/z3.png kit/z1.png fb/r$1.png; bash kit/rev.sh $1; ffmpeg -nostdin -v error -y -i kit/z3.png -i kit/z1.png -filter_complex "[1]scale=-1:705[b];[0][b]hstack,scale=2000:-1" fb/r$1.png; ls -la fb/r$1.png
