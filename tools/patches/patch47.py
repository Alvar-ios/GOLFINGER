s=open('v33.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60])
    s=s.replace(a,b)
# normal soundtrack: Sunny Resort Groove after the four originals
rep("{id:'mS2',t:'Mickelson touching your Daughter',s:0,e:31.74,L:20}];",
    "{id:'mS2',t:'Mickelson touching your Daughter',s:0,e:31.74,L:20},{u:'musica/sunny-resort-groove.m4a',t:'Sunny Resort Groove',s:0,e:40,L:40}];")
# Christmas soundtrack: Happy Christmasters, the three new songs, then the synthesised carols
rep("{u:'navidad/happy-christmasters.m4a',t:'Happy Christmasters',s:0,e:111,L:110},",
    "{u:'navidad/happy-christmasters.m4a',t:'Happy Christmasters',s:0,e:111,L:110},{u:'navidad/shanky-night.m4a',t:'Shanky Night',s:0,e:76,L:75.5},{u:'navidad/pasame-la-copa.m4a',t:'Pásame la Copa',s:0,e:66,L:65},{u:'navidad/seve-is-coming.m4a',t:'Seve is coming tonight',s:0,e:40,L:39.5},")
# a track that fails to load is dropped, the rest keep playing (fallback: the base64 songs)
rep("if(SONG[mN]&&SONG[mN].u){console.warn('villancico',e);SONG.splice(0,SONG.length,...SONG0);mN=0;setTimeout(()=>music(1),50)}",
    "if(SONG[mN]&&SONG[mN].u){console.warn('cancion',e);const bad=SONG[mN];for(const A of[SONG,SONG0]){const k=A.indexOf(bad);if(k>=0)A.splice(k,1)}if(!SONG.length)SONG.push(...SONG0.filter(x=>!x.u));mN=0;setTimeout(()=>music(1),50)}")
open('index.html','w',encoding='utf-8').write(s)
print('ok')
