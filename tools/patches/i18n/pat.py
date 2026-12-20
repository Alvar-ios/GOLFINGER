PAT=[
 [r"^Golpe (\d+)$", r"Stroke $1"],
 [r"^Hoyo (\d+)$", r"Hole $1"],
 [r"^hace (\d+) días?$", r"$1 days ago"],
 [r"^hace (\d+) h$", r"$1 h ago"],
 [r"^hace (\d+) min$", r"$1 min ago"],
 [r"^Viento (.+)$", r"Wind $1"],
 [r"^Hoyo (\d+), (\d+) golpes? desde (.+)$", r"Hole $1, $2 strokes from $3"],

 [r"^El viento la frena (.+)$", r"The wind holds it back $1"],
 [r"^El viento le da (.+) más$", r"The wind gives it $1 more"],
 [r"^El viento la lleva (.+) a la derecha$", r"The wind carries it $1 to the right"],
 [r"^El viento la lleva (.+) a la izquierda$", r"The wind carries it $1 to the left"],
 [r"^Te reta (.+)$", r"$1 challenges you"],
 [r"^Partida de (.+)$", r"$1's match"],
 [r"^A (\d[\d.,]* ?(?:m|cm|yd|yds)\b.*)$", r"$1 away"],
 [r"^Al (.+)$", r"Next: $1"],
 [r"^(\d+) golpes \((.+)\) en (.+), en Golfinger\. ¿Me ganas\?(.*)$", r"$1 strokes ($2) at $3, on Golfinger. Can you beat me?$4"],
]
