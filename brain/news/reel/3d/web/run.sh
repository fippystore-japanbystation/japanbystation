rm -f ../out/p?.mp4
node film.mjs film 0 590 ../out/p1.mp4 & node film.mjs film 590 1180 ../out/p2.mp4 & wait
node film.mjs film 1180 9999 ../out/p3.mp4
