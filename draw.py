"""Draws the LedFx logo: every SVG in svg/.

The numbers here are the logo. Change them here and run build.py; a change made
in an SVG itself is lost at the next build.

All drawings use a box of 512. Angles go clockwise from the top.
"""

from collections.abc import Callable
from dataclasses import dataclass
from math import cos, degrees, hypot, radians, sin

DARK = "#2c2f33"
WHITE = "#ffffff"
BLACK = "#000000"
PLATE = "#1b1d20"
CENTER = 256

# "LedFx" as outlines, from Geist Bold 1.800 (SIL Open Font License 1.1), the
# typeface of LedFx's own pages. It starts at 0 on the baseline; the capitals
# are 203 high, as high as the FX in the round logo.
NAME = (
    "M0 0V-203H43.5V-11.6L19.3 -36.5H137.1V0Z"
    "M226.8 3.4Q203.3 3.4 186 -6.5Q168.6 -16.4 159 -34.4Q149.5 -52.4 149.5 -76.6Q149.5 -100.8 "
    "159 -118.7Q168.6 -136.6 185.8 -146.6Q203.1 -156.7 226.4 -156.7Q249.2 -156.7 266.2 "
    "-146.7Q283.1 -136.7 292.3 -118.1Q301.5 -99.6 301.5 -73.8V-65.1H193.8Q194.8 -46.9 203.8 "
    "-38Q212.8 -29 227.5 -29Q238.5 -29 245.8 -33.7Q253.1 -38.4 256.2 -47.8L299.4 -45.3Q293.2 "
    "-22.2 273.8 -9.4Q254.5 3.4 226.8 3.4ZM193.8 -91.4H257.7Q256.9 -108.2 248.3 -116.6Q239.8 "
    "-124.9 226.4 -124.9Q213.1 -124.9 204.3 -116.1Q195.6 -107.4 193.8 -91.4Z"
    "M382.4 3.4Q363.1 3.4 349 -6.4Q334.9 -16.2 327.2 -34.2Q319.6 -52.2 319.6 -76.6Q319.6 "
    "-101.1 327.3 -119.1Q335 -137.1 349.2 -146.9Q363.4 -156.7 382.4 -156.7Q398.8 -156.7 410.7 "
    "-150Q422.6 -143.3 428.7 -131.4V-203H471.6V0H430.5L429.6 -22.5Q423.3 -10.2 410.9 "
    "-3.4Q398.5 3.4 382.4 3.4ZM396.6 -29.6Q406.9 -29.6 414.1 -34.9Q421.2 -40.2 425 "
    "-50.7Q428.7 -61.2 428.7 -76.6Q428.7 -92.3 425 -102.7Q421.2 -113.2 414.1 -118.4Q406.9 "
    "-123.7 396.6 -123.7Q381.5 -123.7 372.7 -111.1Q363.8 -98.5 363.8 -76.6Q363.8 -55.2 372.7 "
    "-42.4Q381.7 -29.6 396.6 -29.6Z"
    "M507.5 0V-203H647.5V-166.5H526.8L551 -191.4V-98.4L526.8 -117.3H642.4V-81.1H526.8L551 "
    "-100.1V0Z"
    "M659.5 0 714.1 -77.8 661 -153.3H706.6L739.3 -104L771.2 -153.3H817.6L764.8 -77.5L819.1 "
    "0H773.6L739.9 -51.9L706 0Z"
)
NAME_WIDTH = 819

# "Makes your LEDs dance to your music.", from Geist Medium; the capitals are 32 high.
LINE = (
    "M0 0V-32H6.7L16.2 -5.7L25.7 -32H32.3V0H27.5V-23.4L18.9 -0H13.5L4.9 -23.4V0Z"
    "M45.9 0.5Q42.1 0.5 39.9 -1.2Q37.7 -2.9 37.7 -6Q37.7 -9.1 39.5 -10.8Q41.4 -12.6 45.3 "
    "-13.3L53.6 -14.9Q53.6 -17.7 52.3 -19.1Q51 -20.5 48.4 -20.5Q46.1 -20.5 44.8 "
    "-19.4Q43.5 -18.4 43 -16.5L38.1 -16.8Q38.8 -20.4 41.4 -22.4Q44.1 -24.5 48.4 "
    "-24.5Q53.3 -24.5 55.8 -21.9Q58.3 -19.3 58.3 -14.7V-5.3Q58.3 -4.5 58.7 -4.1Q59 -3.8 "
    "59.6 -3.8H60.5V0Q60.3 0.1 59.8 0.1Q59.3 0.1 58.7 0.1Q57.2 0.1 56.1 -0.4Q55 -0.9 "
    "54.4 -2Q53.9 -3.1 53.9 -5.1L54.4 -4.9Q54 -3.3 52.8 -2.1Q51.6 -0.8 49.8 -0.1Q48 0.5 "
    "45.9 0.5Z"
    "M46.6 -3.2Q48.8 -3.2 50.3 -4.1Q51.9 -4.9 52.7 -6.4Q53.6 -7.9 53.6 -9.8V-11.3L46.6 "
    "-10Q44.4 -9.5 43.5 -8.7Q42.6 -7.8 42.6 -6.4Q42.6 -4.9 43.7 -4.1Q44.8 -3.2 46.6 -3.2Z"
    "M64.3 0V-32H69.1V-12.1L79.8 -24H85.9L76.5 -13.9L86.2 0H80.7L73.3 -10.9L69.1 -6.4V0Z"
    "M99 0.5Q95.5 0.5 93 -1Q90.4 -2.5 89 -5.4Q87.6 -8.2 87.6 -12Q87.6 -15.8 89 "
    "-18.6Q90.4 -21.4 92.9 -23Q95.5 -24.5 98.9 -24.5Q102.1 -24.5 104.6 -23Q107.1 -21.5 "
    "108.5 -18.7Q109.8 -15.8 109.8 -11.8V-10.6H92.6Q92.8 -7.1 94.5 -5.3Q96.2 -3.6 99 "
    "-3.6Q101.2 -3.6 102.6 -4.6Q104 -5.5 104.5 -7.2L109.5 -6.9Q108.5 -3.5 105.8 -1.5Q103 "
    "0.5 99 0.5Z"
    "M92.6 -14.2H104.8Q104.6 -17.4 102.9 -18.9Q101.3 -20.4 98.9 -20.4Q96.3 -20.4 94.7 "
    "-18.9Q93 -17.3 92.6 -14.2Z"
    "M123.9 0.5Q120.4 0.5 118.1 -0.5Q115.8 -1.5 114.6 -3.4Q113.3 -5.2 113.2 -7.6L118.1 "
    "-7.8Q118.4 -5.8 119.7 -4.6Q121.1 -3.5 123.9 -3.5Q126.1 -3.5 127.3 -4.2Q128.5 -4.9 "
    "128.5 -6.5Q128.5 -7.4 128.1 -8Q127.7 -8.5 126.6 -9Q125.4 -9.4 123.1 -9.8Q119.6 "
    "-10.5 117.6 -11.4Q115.6 -12.4 114.8 -13.7Q114 -15.1 114 -17.1Q114 -20.4 116.5 "
    "-22.4Q119 -24.5 123.7 -24.5Q127 -24.5 129.1 -23.4Q131.2 -22.3 132.3 -20.5Q133.4 "
    "-18.7 133.6 -16.6L128.7 -16.4Q128.6 -17.5 128.1 -18.4Q127.5 -19.4 126.4 -20Q125.4 "
    "-20.5 123.6 -20.5Q121.3 -20.5 120.1 -19.6Q119 -18.7 119 -17.3Q119 -16.2 119.4 "
    "-15.5Q119.9 -14.8 121 -14.4Q122.1 -14 124.1 -13.6Q127.7 -13.1 129.7 -12.2Q131.8 "
    "-11.2 132.7 -9.9Q133.5 -8.5 133.5 -6.5Q133.5 -3.2 130.9 -1.3Q128.2 0.5 123.9 0.5Z"
    "M151.2 6.8V2.9H154.1Q155.3 2.9 155.9 2.5Q156.5 2.1 156.8 1.3L157.6 -0.7H156.1L147.4 "
    "-24H152.5L159.1 -5.2L165.3 -24H170.4L160.8 2.8Q160.1 4.9 158.7 5.8Q157.3 6.8 154.8 "
    "6.8Z"
    "M183.4 0.5Q180 0.5 177.4 -1Q174.8 -2.5 173.4 -5.4Q172 -8.2 172 -12Q172 -15.8 173.4 "
    "-18.6Q174.8 -21.4 177.4 -23Q180 -24.5 183.4 -24.5Q186.8 -24.5 189.4 -23Q191.9 -21.4 "
    "193.4 -18.6Q194.8 -15.8 194.8 -12Q194.8 -8.2 193.4 -5.4Q191.9 -2.5 189.4 -1Q186.8 "
    "0.5 183.4 0.5Z"
    "M183.4 -3.6Q186.4 -3.6 188.1 -5.8Q189.8 -8 189.8 -12Q189.8 -15.9 188.1 -18.1Q186.4 "
    "-20.4 183.4 -20.4Q180.4 -20.4 178.7 -18.1Q177 -15.9 177 -12Q177 -8 178.7 -5.8Q180.4 "
    "-3.6 183.4 -3.6Z"
    "M207.5 0.5Q203.8 0.5 201.7 -1.9Q199.6 -4.3 199.6 -8.5V-24H204.4V-9.8Q204.4 -6.5 "
    "205.5 -5Q206.6 -3.5 208.9 -3.5Q211.5 -3.5 213 -5.2Q214.4 -6.9 214.4 "
    "-9.9V-24H219.2V0H214.8L214.7 -6.3L215.4 -6Q214.7 -2.8 212.7 -1.1Q210.7 0.5 207.5 "
    "0.5Z"
    "M226 0V-24H230.4L230.6 -17.6L230.1 -17.7Q230.6 -21 232.1 -22.5Q233.6 -24 236.2 "
    "-24H238.5V-19.7H236.2Q234.4 -19.7 233.2 -19.1Q232 -18.5 231.4 -17.3Q230.8 -16.1 "
    "230.8 -14.1V0Z"
    "M255.2 0V-32H260.1V-1.8L257.5 -4.4H275.6V0Z"
    "M279.5 0V-32H300.3V-27.6H284.3V-18.2H299.8V-13.9H284.3V-4.4H300.7V0Z"
    "M306.6 0V-32H316.9Q324.4 -32 328.4 -27.8Q332.5 -23.7 332.5 -16Q332.5 -8.3 328.5 "
    "-4.1Q324.5 0 317.1 0Z"
    "M311.4 -4.4H316.9Q322.2 -4.4 324.8 -7.3Q327.4 -10.2 327.4 -16Q327.4 -21.8 324.8 "
    "-24.7Q322.2 -27.6 316.9 -27.6H311.4Z"
    "M347.5 0.5Q344 0.5 341.6 -0.5Q339.3 -1.5 338.1 -3.4Q336.9 -5.2 336.7 -7.6L341.6 "
    "-7.8Q342 -5.8 343.3 -4.6Q344.6 -3.5 347.5 -3.5Q349.7 -3.5 350.9 -4.2Q352.1 -4.9 "
    "352.1 -6.5Q352.1 -7.4 351.7 -8Q351.3 -8.5 350.1 -9Q348.9 -9.4 346.6 -9.8Q343.1 "
    "-10.5 341.2 -11.4Q339.2 -12.4 338.4 -13.7Q337.6 -15.1 337.6 -17.1Q337.6 -20.4 340.1 "
    "-22.4Q342.5 -24.5 347.2 -24.5Q350.5 -24.5 352.6 -23.4Q354.7 -22.3 355.8 -20.5Q356.9 "
    "-18.7 357.1 -16.6L352.2 -16.4Q352.2 -17.5 351.6 -18.4Q351.1 -19.4 350 -20Q348.9 "
    "-20.5 347.1 -20.5Q344.8 -20.5 343.7 -19.6Q342.5 -18.7 342.5 -17.3Q342.5 -16.2 343 "
    "-15.5Q343.4 -14.8 344.6 -14.4Q345.7 -14 347.6 -13.6Q351.2 -13.1 353.3 -12.2Q355.4 "
    "-11.2 356.2 -9.9Q357.1 -8.5 357.1 -6.5Q357.1 -3.2 354.4 -1.3Q351.8 0.5 347.5 0.5Z"
    "M381.9 0.5Q378.8 0.5 376.5 -1Q374.3 -2.5 373.1 -5.3Q371.9 -8.1 371.9 -12Q371.9 "
    "-15.8 373.1 -18.6Q374.3 -21.4 376.6 -23Q378.8 -24.5 381.9 -24.5Q384.3 -24.5 386.3 "
    "-23.5Q388.2 -22.5 389.2 -20.6V-32H394V0H389.6L389.4 -3.6Q388.4 -1.6 386.4 "
    "-0.6Q384.4 0.5 381.9 0.5Z"
    "M383.1 -3.6Q385.1 -3.6 386.5 -4.6Q387.8 -5.6 388.5 -7.5Q389.2 -9.4 389.2 -12Q389.2 "
    "-14.7 388.5 -16.5Q387.8 -18.4 386.5 -19.4Q385.1 -20.4 383.1 -20.4Q380.3 -20.4 378.5 "
    "-18.1Q376.8 -15.9 376.8 -12Q376.8 -8.1 378.5 -5.9Q380.3 -3.6 383.1 -3.6Z"
    "M407 0.5Q403.3 0.5 401.1 -1.2Q398.8 -2.9 398.8 -6Q398.8 -9.1 400.7 -10.8Q402.6 "
    "-12.6 406.5 -13.3L414.7 -14.9Q414.7 -17.7 413.4 -19.1Q412.1 -20.5 409.6 -20.5Q407.3 "
    "-20.5 406 -19.4Q404.6 -18.4 404.2 -16.5L399.2 -16.8Q399.9 -20.4 402.6 -22.4Q405.3 "
    "-24.5 409.6 -24.5Q414.4 -24.5 417 -21.9Q419.5 -19.3 419.5 -14.7V-5.3Q419.5 -4.5 "
    "419.8 -4.1Q420.1 -3.8 420.8 -3.8H421.7V0Q421.4 0.1 420.9 0.1Q420.4 0.1 419.9 "
    "0.1Q418.3 0.1 417.2 -0.4Q416.1 -0.9 415.6 -2Q415 -3.1 415 -5.1L415.5 -4.9Q415.2 "
    "-3.3 414 -2.1Q412.8 -0.8 411 -0.1Q409.2 0.5 407 0.5Z"
    "M407.8 -3.2Q410 -3.2 411.5 -4.1Q413 -4.9 413.9 -6.4Q414.7 -7.9 414.7 "
    "-9.8V-11.3L407.7 -10Q405.6 -9.5 404.7 -8.7Q403.8 -7.8 403.8 -6.4Q403.8 -4.9 404.8 "
    "-4.1Q405.9 -3.2 407.8 -3.2Z"
    "M425.7 0V-24H430L430.2 -17.6L429.6 -17.9Q430 -20.2 431.1 -21.7Q432.3 -23.1 433.9 "
    "-23.8Q435.5 -24.5 437.4 -24.5Q440.1 -24.5 441.9 -23.3Q443.7 -22.1 444.6 -20.1Q445.5 "
    "-18 445.5 -15.4V0H440.7V-14Q440.7 -16.1 440.3 -17.5Q439.8 -19 438.8 -19.7Q437.8 "
    "-20.5 436.1 -20.5Q433.6 -20.5 432 -18.8Q430.4 -17.2 430.4 -14V0Z"
    "M461.6 0.5Q458.2 0.5 455.6 -1Q453.1 -2.5 451.6 -5.4Q450.2 -8.2 450.2 -12Q450.2 "
    "-15.8 451.6 -18.6Q453.1 -21.4 455.6 -23Q458.2 -24.5 461.6 -24.5Q464.5 -24.5 466.8 "
    "-23.5Q469.1 -22.5 470.5 -20.5Q471.9 -18.6 472.3 -15.8L467.4 -15.5Q467 -17.9 465.4 "
    "-19.1Q463.9 -20.4 461.6 -20.4Q458.6 -20.4 456.9 -18.1Q455.2 -15.9 455.2 -12Q455.2 "
    "-8 456.9 -5.8Q458.6 -3.6 461.6 -3.6Q463.9 -3.6 465.4 -4.9Q467 -6.2 467.4 -8.8L472.3 "
    "-8.5Q471.9 -5.8 470.5 -3.7Q469.1 -1.7 466.8 -0.6Q464.6 0.5 461.6 0.5Z"
    "M486.5 0.5Q483 0.5 480.5 -1Q477.9 -2.5 476.5 -5.4Q475.2 -8.2 475.2 -12Q475.2 -15.8 "
    "476.5 -18.6Q477.9 -21.4 480.5 -23Q483 -24.5 486.4 -24.5Q489.7 -24.5 492.1 -23Q494.6 "
    "-21.5 496 -18.7Q497.4 -15.8 497.4 -11.8V-10.6H480.1Q480.3 -7.1 482 -5.3Q483.7 -3.6 "
    "486.6 -3.6Q488.7 -3.6 490.1 -4.6Q491.5 -5.5 492 -7.2L497 -6.9Q496.1 -3.5 493.3 "
    "-1.5Q490.5 0.5 486.5 0.5Z"
    "M480.1 -14.2H492.3Q492.1 -17.4 490.5 -18.9Q488.9 -20.4 486.4 -20.4Q483.8 -20.4 "
    "482.2 -18.9Q480.6 -17.3 480.1 -14.2Z"
    "M522.8 0Q519.3 0 517.7 -1.6Q516.1 -3.1 516.1 -6.5V-29.6H520.9V-6.8Q520.9 -5.2 521.6 "
    "-4.5Q522.3 -3.9 523.8 -3.9H527.2V0Z"
    "M512.5 -20.1V-24H527.2V-20.1Z"
    "M541.3 0.5Q537.8 0.5 535.3 -1Q532.7 -2.5 531.3 -5.4Q529.9 -8.2 529.9 -12Q529.9 "
    "-15.8 531.3 -18.6Q532.7 -21.4 535.3 -23Q537.8 -24.5 541.3 -24.5Q544.7 -24.5 547.2 "
    "-23Q549.8 -21.4 551.2 -18.6Q552.6 -15.8 552.6 -12Q552.6 -8.2 551.2 -5.4Q549.8 -2.5 "
    "547.2 -1Q544.7 0.5 541.3 0.5Z"
    "M541.3 -3.6Q544.3 -3.6 546 -5.8Q547.7 -8 547.7 -12Q547.7 -15.9 546 -18.1Q544.3 "
    "-20.4 541.3 -20.4Q538.2 -20.4 536.5 -18.1Q534.8 -15.9 534.8 -12Q534.8 -8 536.5 "
    "-5.8Q538.2 -3.6 541.3 -3.6Z"
    "M570.2 6.8V2.9H573.1Q574.3 2.9 574.9 2.5Q575.5 2.1 575.8 1.3L576.6 -0.7H575.1L566.4 "
    "-24H571.5L578.1 -5.2L584.4 -24H589.4L579.9 2.8Q579.1 4.9 577.7 5.8Q576.3 6.8 573.8 "
    "6.8Z"
    "M602.4 0.5Q599 0.5 596.4 -1Q593.9 -2.5 592.4 -5.4Q591 -8.2 591 -12Q591 -15.8 592.4 "
    "-18.6Q593.9 -21.4 596.4 -23Q599 -24.5 602.4 -24.5Q605.9 -24.5 608.4 -23Q611 -21.4 "
    "612.4 -18.6Q613.8 -15.8 613.8 -12Q613.8 -8.2 612.4 -5.4Q611 -2.5 608.4 -1Q605.9 0.5 "
    "602.4 0.5Z"
    "M602.4 -3.6Q605.5 -3.6 607.1 -5.8Q608.8 -8 608.8 -12Q608.8 -15.9 607.1 -18.1Q605.5 "
    "-20.4 602.4 -20.4Q599.4 -20.4 597.7 -18.1Q596 -15.9 596 -12Q596 -8 597.7 -5.8Q599.4 "
    "-3.6 602.4 -3.6Z"
    "M626.5 0.5Q622.9 0.5 620.7 -1.9Q618.6 -4.3 618.6 -8.5V-24H623.4V-9.8Q623.4 -6.5 "
    "624.5 -5Q625.6 -3.5 627.9 -3.5Q630.5 -3.5 632 -5.2Q633.4 -6.9 633.4 "
    "-9.9V-24H638.2V0H633.8L633.7 -6.3L634.4 -6Q633.7 -2.8 631.7 -1.1Q629.7 0.5 626.5 "
    "0.5Z"
    "M645 0V-24H649.4L649.6 -17.6L649.2 -17.7Q649.7 -21 651.2 -22.5Q652.7 -24 655.2 "
    "-24H657.5V-19.7H655.2Q653.4 -19.7 652.2 -19.1Q651 -18.5 650.4 -17.3Q649.8 -16.1 "
    "649.8 -14.1V0Z"
    "M673.7 0V-24H678.1L678.2 -18L677.7 -18.2Q678.1 -20.2 679.1 -21.6Q680.1 -23 681.6 "
    "-23.8Q683.1 -24.5 684.8 -24.5Q687.9 -24.5 689.9 -22.8Q691.8 -21.1 692.3 -18L691.5 "
    "-18Q691.9 -20.1 692.9 -21.6Q693.9 -23 695.4 -23.8Q696.9 -24.5 698.9 -24.5Q701.4 "
    "-24.5 703.2 -23.5Q704.9 -22.4 705.9 -20.4Q706.8 -18.3 706.8 -15.4V0H702V-14.3Q702 "
    "-17.4 700.9 -18.9Q699.8 -20.5 697.5 -20.5Q696 -20.5 694.8 -19.7Q693.7 -19 693.1 "
    "-17.5Q692.5 -16.1 692.5 -14V0H688V-14Q688 -17.1 686.9 -18.8Q685.9 -20.5 683.5 "
    "-20.5Q682 -20.5 680.9 -19.7Q679.7 -19 679.1 -17.5Q678.5 -16.1 678.5 -14V0Z"
    "M720.9 0.5Q717.2 0.5 715.1 -1.9Q713 -4.3 713 -8.5V-24H717.8V-9.8Q717.8 -6.5 718.9 "
    "-5Q720 -3.5 722.3 -3.5Q724.9 -3.5 726.4 -5.2Q727.8 -6.9 727.8 "
    "-9.9V-24H732.6V0H728.1L728.1 -6.3L728.8 -6Q728.1 -2.8 726.1 -1.1Q724 0.5 720.9 0.5Z"
    "M748.2 0.5Q744.7 0.5 742.4 -0.5Q740 -1.5 738.8 -3.4Q737.6 -5.2 737.4 -7.6L742.4 "
    "-7.8Q742.7 -5.8 744 -4.6Q745.3 -3.5 748.2 -3.5Q750.4 -3.5 751.6 -4.2Q752.8 -4.9 "
    "752.8 -6.5Q752.8 -7.4 752.4 -8Q752 -8.5 750.8 -9Q749.6 -9.4 747.3 -9.8Q743.9 -10.5 "
    "741.9 -11.4Q739.9 -12.4 739.1 -13.7Q738.3 -15.1 738.3 -17.1Q738.3 -20.4 740.8 "
    "-22.4Q743.3 -24.5 747.9 -24.5Q751.2 -24.5 753.4 -23.4Q755.5 -22.3 756.6 -20.5Q757.7 "
    "-18.7 757.9 -16.6L753 -16.4Q752.9 -17.5 752.3 -18.4Q751.8 -19.4 750.7 -20Q749.6 "
    "-20.5 747.8 -20.5Q745.5 -20.5 744.4 -19.6Q743.3 -18.7 743.3 -17.3Q743.3 -16.2 743.7 "
    "-15.5Q744.2 -14.8 745.3 -14.4Q746.4 -14 748.3 -13.6Q751.9 -13.1 754 -12.2Q756.1 "
    "-11.2 756.9 -9.9Q757.8 -8.5 757.8 -6.5Q757.8 -3.2 755.1 -1.3Q752.5 0.5 748.2 0.5Z"
    "M762.7 0V-24H767.5V0Z"
    "M762.6 -27.5V-32.2H767.6V-27.5Z"
    "M783.7 0.5Q780.2 0.5 777.6 -1Q775.1 -2.5 773.7 -5.4Q772.3 -8.2 772.3 -12Q772.3 "
    "-15.8 773.7 -18.6Q775.1 -21.4 777.6 -23Q780.2 -24.5 783.7 -24.5Q786.6 -24.5 788.8 "
    "-23.5Q791.1 -22.5 792.5 -20.5Q794 -18.6 794.3 -15.8L789.4 -15.5Q789 -17.9 787.5 "
    "-19.1Q785.9 -20.4 783.7 -20.4Q780.6 -20.4 778.9 -18.1Q777.2 -15.9 777.2 -12Q777.2 "
    "-8 778.9 -5.8Q780.6 -3.6 783.7 -3.6Q785.9 -3.6 787.5 -4.9Q789 -6.2 789.4 -8.8L794.3 "
    "-8.5Q794 -5.8 792.5 -3.7Q791.1 -1.7 788.9 -0.6Q786.6 0.5 783.7 0.5Z"
    "M797.6 0V-5.7H803.5V0Z"
)
LINE_WIDTH = 803


# The rainbow -----------------------------------------------------------------


@dataclass(frozen=True)
class Rainbow:
    """A rainbow around the center. Its hue also moves with the radius, so the colors lean.

    Measured from the original PNGs; see the README.
    """

    turn: int  # 1: the hue grows clockwise, -1: counter-clockwise
    hue: float  # the hue at the center, straight up
    lean: float  # degrees of hue for each unit of radius
    low: int  # the darkest and the lightest a channel gets
    high: int
    sectors: int

    def color(self, hue: float) -> str:
        def channel(shift: int) -> int:
            distance = abs((hue - shift + 180) % 360 - 180)
            share = min(1.0, max(0.0, 2 - distance / 60))
            return round(self.low + (self.high - self.low) * share)

        return f"#{channel(0):02x}{channel(120):02x}{channel(240):02x}"

    def at(self, angle: float, radius: float) -> str:
        return self.color(self.hue + self.turn * angle + self.lean * radius)


RIM = Rainbow(turn=-1, hue=270, lean=360 / 256, low=0x47, high=0xFF, sectors=48)
# The square has the same colors at the same angles as the rim, but there is more
# room outside the disc, so its rainbow leans less.
SQUARE = Rainbow(turn=-1, hue=134, lean=0.486, low=0x47, high=0xFF, sectors=72)


def rainbow(colors: Rainbow, inner: float, outer: Callable[[float], float]) -> str:
    """Sectors from the center to beyond the outer edge. The caller clips them.

    SVG has no conic gradient. A sector is so narrow that a straight gradient
    has the same colors, and all share one list of stops. Each reaches
    under the next, so that no background shows through where two meet.
    """
    step = 360 / colors.sectors
    stops = "".join(
        f'<stop offset="{n / 6:.4g}" stop-color="{colors.color(n * 60)}"/>' for n in range(7)
    )
    gradients = [f'<linearGradient id="hues">{stops}</linearGradient>']
    sectors = []
    for n in range(colors.sectors):
        angle = n * step
        middle = (inner + outer(angle)) / 2
        across = (cos(radians(angle)), sin(radians(angle)))
        out = (across[1], -across[0])
        around = colors.turn * degrees(1 / middle)
        slope = [around * a + colors.lean * o for a, o in zip(across, out, strict=True)]
        steepness = hypot(*slope) ** 2
        hue = (colors.hue + colors.turn * angle + colors.lean * middle) % 360
        start = [CENTER + middle * o - hue * s / steepness for o, s in zip(out, slope, strict=True)]
        end = [a + 360 * s / steepness for a, s in zip(start, slope, strict=True)]
        gradients.append(
            f'<linearGradient id="h{n}" xlink:href="#hues" gradientUnits="userSpaceOnUse"'
            f' spreadMethod="repeat" x1="{start[0]:.1f}" y1="{start[1]:.1f}"'
            f' x2="{end[0]:.1f}" y2="{end[1]:.1f}"/>'
        )
        # The last sector must not cover the first, so the first comes once more on top.
        for back, front in [(n, 1.5), (0, 0.5)][: 2 if n == colors.sectors - 1 else 1]:
            corners = []
            for a in ((back - 0.5) * step, (back + front) * step):
                reach = outer(a) * 1.2
                corners.append(
                    f"{CENTER + reach * sin(radians(a)):.1f} {CENTER - reach * cos(radians(a)):.1f}"
                )
            sectors.append(
                f'<path fill="url(#h{back})" d="M{CENTER} {CENTER}L{corners[0]}L{corners[1]}Z"/>'
            )
    return f"<defs>{''.join(gradients)}</defs>\n" + "\n".join(sectors)


# The FX ----------------------------------------------------------------------


def number(value: float) -> str:
    return f"{value:.2f}".rstrip("0").rstrip(".")


def path(*shapes: list[tuple[float, float]]) -> str:
    return "".join(
        "M" + "L".join(f"{number(x)} {number(y)}" for x, y in shape) + "Z" for shape in shapes
    )


@dataclass(frozen=True)
class Fx:
    """The FX, by its five horizontal lines and its width around a middle."""

    top: float = 154.5
    bar: float = 195.5  # where the F's upper bar ends
    arm: float = 215  # where its lower bar starts
    middle: float = 256
    bottom: float = 357.5
    width: float = 363
    center: float = CENTER
    stroke: float = 61  # of a slanted stroke, for a width of 363
    gap: float = 29.5  # between the F's lower bar and the X, for a width of 363

    def path(self) -> str:
        scale = self.width / 363
        stroke = self.stroke * scale
        slant = (106 * scale - stroke / 2) / (self.middle - self.top)
        left = self.center - self.width / 2
        x = self.center + 75.5 * scale  # the X's middle
        waist = x - stroke / 2

        def along(start: float, line: float) -> float:
            """How far a stroke has moved sideways from the middle line."""
            return start + slant * abs(self.middle - line)

        inside = 106 * scale - stroke
        notch = inside / slant
        bar_left = left + 9.5 * scale
        arm_left = left + 54.5 * scale
        arm_right = waist - self.gap * scale
        foot = slant * (self.bottom - self.middle)
        # Where the leg's left edge meets the slanted end of the lower bar.
        elbow = (self.bottom + self.arm - (arm_left - left) / slant) / 2
        return path(
            [
                (bar_left, self.top),
                (x - inside, self.top),
                (x, self.top + notch),
                (x + inside, self.top),
                (x + inside + stroke, self.top),
                (x + stroke / 2, self.middle),
                (x + stroke / 2 + foot, self.bottom),
                (x - stroke / 2 + foot, self.bottom),
                (x, self.middle + stroke / 2 / slant),
                (x + stroke / 2 - foot, self.bottom),
                (waist - foot, self.bottom),
                (waist, self.middle),
                (waist - slant * (self.middle - self.bar), self.bar),
                (bar_left + slant * (self.bar - self.top), self.bar),
            ],
            [
                (left, self.bottom),
                (left + stroke, self.bottom),
                (left + stroke + foot, self.middle),
                (arm_right, self.middle),
                (arm_right - slant * (self.middle - self.arm), self.arm),
                (arm_left, self.arm),
                (arm_left + slant * (elbow - self.arm), elbow),
            ],
        )


# The pictures ----------------------------------------------------------------


@dataclass(frozen=True)
class Drawing:
    body: str
    width: int = 512
    height: int = 512

    def svg(self, width: int | None = None, height: int | None = None) -> str:
        """The whole file, on request in the middle of a box of another shape."""
        width, height = width or self.width, height or self.height
        scale = max(self.width / width, self.height / height)
        box = (width * scale, height * scale)
        corner = ((self.width - box[0]) / 2, (self.height - box[1]) / 2)
        view = " ".join(number(value) for value in (*corner, *box))
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"'
            f' width="{width}" height="{height}" viewBox="{view}">\n'
            f"<title>LedFx</title>\n{self.body}\n</svg>\n"
        )


def circle(radius: float, fill: str) -> str:
    return f'<circle cx="{CENTER}" cy="{CENTER}" r="{number(radius)}" fill="{fill}"/>'


def letters(fx: Fx, fill: str = WHITE) -> str:
    return f'<path fill="{fill}" d="{fx.path()}"/>'


def rim(inner: float, *, hollow: bool = False) -> str:
    """The rainbow from the inner radius to the edge of the box."""
    edge = "M256 0A256 256 0 0 1 256 512A256 256 0 0 1 256 0Z"
    if hollow:
        r, top, bottom = number(inner), number(CENTER - inner), number(CENTER + inner)
        edge += f"M256 {top}A{r} {r} 0 0 0 256 {bottom}A{r} {r} 0 0 0 256 {top}Z"
    return (
        f'<clipPath id="rim"><path d="{edge}"/></clipPath>\n'
        f'<g clip-path="url(#rim)">\n{rainbow(RIM, inner, lambda _: 256)}\n</g>'
    )


def icon(inner: float = 231, fx: Fx | None = None) -> str:
    """The round logo: a rainbow rim, a dark disc, a white FX."""
    return f"{rim(inner)}\n{circle(inner, DARK)}\n{letters(fx or Fx())}"


def small_icon(size: int, lines: tuple[float, ...], width: float, edge: float) -> str:
    """The round logo for one small size, given in that size's pixels.

    The FX is larger, the rim thinner, and the FX's horizontal lines lie between
    two pixels, so that they stay sharp.
    """
    pixel = 512 / size
    fx = Fx(*(line * pixel for line in lines), width=width * pixel)
    return icon(CENTER - edge * pixel, fx)


def square(inner: float = 227, scale: float = 1) -> str:
    """The rainbow to all four edges, for places that cut out their own shape."""

    def edge(angle: float) -> float:
        return CENTER / max(abs(sin(radians(angle))), abs(cos(radians(angle))))

    classic = Fx()
    lines = (classic.top, classic.bar, classic.arm, classic.middle, classic.bottom)
    fx = Fx(*(CENTER + (line - CENTER) * scale for line in lines), width=363 * scale)
    return f"{rainbow(SQUARE, inner, edge)}\n{circle(inner, DARK)}\n{letters(fx)}"


def mark(fill: str) -> str:
    """The FX alone, 508 wide in a box of 512 by 320."""
    scale = 508 / 363
    lines = (160 + (line - CENTER) * scale for line in (154.5, 195.5, 215, 256, 357.5))
    return letters(Fx(*lines, width=508), fill)


# The free space round the wide logo, and between the icon and the name.
MARGIN = 48
GAP = 90


def wide(color: str) -> Drawing:
    """The round logo with the name beside it."""
    name = f'<path fill="{color}" transform="translate({512 + GAP} 357.5)" d="{NAME}"/>'
    width = 512 + GAP + NAME_WIDTH
    return Drawing(
        placed(f"{icon()}\n{name}", MARGIN, MARGIN, 1), width + 2 * MARGIN, 512 + 2 * MARGIN
    )


def placed(body: str, x: float, y: float, scale: float) -> str:
    return f'<g transform="translate({number(x)} {number(y)}) scale({scale:.4g})">\n{body}\n</g>'


def plate(width: int, height: int, logo: float, corner: int = 0, *, line: bool = False) -> Drawing:
    """The wide logo on a dark plate of its own, for places with only one picture."""
    name = wide(WHITE)
    scale = logo / name.width
    left, top = (width - logo) / 2, (height - name.height * scale) / 2
    body = f'<rect width="{width}" height="{height}" rx="{corner}" fill="{PLATE}"/>\n'
    if line:
        top -= 50
        start = (width - LINE_WIDTH) / 2
        body += f'<path fill="#d3d6da" transform="translate({number(start)} 508)" d="{LINE}"/>\n'
    return Drawing(body + placed(name.body, left, top, scale), width, height)


# How many LEDs are lit in each column of the wall, as in a picture of music.
MUSIC = (
    *(3, 5, 7, 6, 8, 10, 8, 6, 7, 5, 4, 6, 8, 9, 7, 5, 6),
    *(9, 11, 9, 7, 8, 6, 4, 5, 7, 8, 6, 5, 6, 4, 3, 4, 2),
)


def wall(
    rows: int = 12, pitch: int = 20, radius: float = 7, music: tuple[int, ...] = MUSIC
) -> Drawing:
    """A wall of LEDs that shows music, for places that put the logo and the name on top."""
    width, height = len(music) * pitch, rows * pitch
    lights = [f'<rect width="{width}" height="{height}" fill="{PLATE}"/>']
    for column, lit in enumerate(music):
        color = RIM.color((310 + 320 * column / (len(music) - 1)) % 360)
        for row in range(rows):
            # The light grows from the bottom to the top of a column. The rest is off.
            on = row < lit
            look = f'fill="{color}" opacity="{0.35 + 0.65 * (row + 1) / lit:.2f}"'
            lights.append(
                f'<circle cx="{(column + 0.5) * pitch:g}" cy="{height - (row + 0.5) * pitch:g}"'
                f' r="{radius:g}" {look if on else f'fill="{DARK}"'}/>'
            )
    return Drawing("\n".join(lights), width, height)


# The pictures in LedFx's setup for Windows, in pixels at 100%. The setup cuts off at the
# top what its page has no room for: that depends a little on the scaling.
SETUP_SIDE = (190, 500)
SETUP_HEADER = (240, 90)


def quiet_wall(width: int, height: int, music: tuple[int, ...], rows: int, right: int) -> str:
    """The wall as a hint behind the logo, in the lower right, down to the edge."""
    lights = wall(rows, music=music)
    scale = right / lights.width
    return f'<g opacity="0.5">{placed(lights.body, width - right, height - lights.height * scale, scale)}</g>'


def setup_side() -> Drawing:
    """Beside the first and the last page of the setup."""
    width, height = SETUP_SIDE
    logo, name = 108, 96
    top = height - 345
    scale = name / NAME_WIDTH
    return Drawing(
        f'<rect width="{width}" height="{height}" fill="{PLATE}"/>\n'
        + quiet_wall(width, height, MUSIC[10:25], 11, width)
        + "\n"
        + placed(icon(), (width - logo) / 2, top, logo / 512)
        + f'\n<path fill="{WHITE}" transform="translate({number((width - name) / 2)} '
        f'{top + logo + 42}) scale({scale:.4g})" d="{NAME}"/>',
        width,
        height,
    )


def setup_header() -> Drawing:
    """At the right of the line with the title, on the other pages. Its middle always shows."""
    width, height = SETUP_HEADER
    logo = 44
    lights = quiet_wall(width, height, MUSIC[12:34], 7, width)
    # The LEDs come up out of the dark, so that no edge of the picture shows.
    fade = (
        f'<linearGradient id="dark"><stop stop-color="{PLATE}"/>'
        f'<stop offset="0.75" stop-color="{PLATE}" stop-opacity="0"/></linearGradient>'
    )
    return Drawing(
        f'<defs>{fade}</defs>\n<rect width="{width}" height="{height}" fill="{PLATE}"/>\n{lights}\n'
        f'<rect width="{width}" height="{height}" fill="url(#dark)"/>\n'
        + placed(icon(), width - logo - 14, (height - logo) / 2, logo / 512),
        width,
        height,
    )


def cross(arm: float = 22, thickness: float = 13, ends: str = "round") -> str:
    """The uninstaller's badge."""
    return (
        '<linearGradient id="cross" x2="0" y2="1"><stop stop-color="#ea6420"/>'
        '<stop offset="1" stop-color="#cf3f0b"/></linearGradient>\n'
        '<circle cx="424" cy="431" r="73" fill="url(#cross)"/>'
        f'<path stroke="#fff" stroke-width="{number(thickness)}" stroke-linecap="{ends}"'
        f' d="M{number(424 - arm)} {number(431 - arm)}l{number(2 * arm)} {number(2 * arm)}'
        f'm0 {number(-2 * arm)}l{number(-2 * arm)} {number(2 * arm)}"/>'
    )


# Half the width of the badge in the small sizes, in pixels.
BADGE = {16: 4, 20: 5, 24: 6, 32: 6, 40: 8, 48: 8}


def small_cross(size: int) -> str:
    """The badge for a small size: larger, and with its middle between two pixels."""
    half = BADGE[size]
    middle = 512 * (1 - half / size)
    scale = 512 * half / size / 73
    pixel = 73 / half
    badge = cross(round(half / 2) * pixel, (1 if half < 8 else 1.5) * pixel, "butt")
    return placed(badge, middle - 424 * scale, middle - 431 * scale, scale)


# The sizes that have a drawing of their own: the FX's lines, its width, the rim.
SMALL = {
    16: ((4, 6, 7, 8, 12), 12, 1),
    20: ((5, 7, 8, 10, 15), 15, 1),
    24: ((6, 8, 9, 12, 18), 18.4, 1),
    32: ((9, 12, 13, 16, 23), 25, 1.25),
    40: ((11, 15, 16.5, 20, 29), 29, 1.75),
    48: ((14, 18, 20, 24, 34), 35.5, 2.2),
}


def drawings() -> dict[str, Drawing]:
    """Every still picture, by its name in svg/."""
    small = {size: small_icon(size, *how) for size, how in SMALL.items()}
    pictures = {
        "icon": Drawing(icon()),
        "icon-bold": Drawing(small[32]),
        "square": Drawing(square()),
        "maskable": Drawing(square(inner=215, scale=0.9)),
        "ring": Drawing(rim(231, hollow=True)),
        "fx-white": Drawing(mark(WHITE), 512, 320),
        "fx-black": Drawing(mark(BLACK), 512, 320),
        "wide-on-light": wide(DARK),
        "wide-on-dark": wide(WHITE),
        "banner": plate(1320, 512, 1160, 64),
        "social": plate(1280, 640, 900, line=True),
        "discord-banner": wall(),
        "setup-side": setup_side(),
        "setup-header": setup_header(),
    }
    pictures["uninstall"] = Drawing(f"{icon()}\n{cross()}")
    for size, body in small.items():
        pictures[f"small/icon-{size}"] = Drawing(body)
        pictures[f"small/uninstall-{size}"] = Drawing(f"{body}\n{small_cross(size)}")
    return pictures


# The animation ---------------------------------------------------------------

# As in the original, which has 121 pictures at 30 a second: the rim makes four
# turns to the left, while strokes write the FX.
FRAMES = 121
SECONDS = FRAMES / 30


@dataclass(frozen=True)
class Stroke:
    """A line that uncovers a part of the FX while it is drawn."""

    line: str
    length: float
    start: int  # frames
    end: int


BAR_AND_X = (
    Stroke("M70 175H271.3L340 267.4", 317, 25, 70),
    Stroke("M240.8 377.6L340 246.6", 165, 49, 70),
    Stroke("M331.5 256L421.2 135.7", 151, 72, 87),
    Stroke("M331.5 256L421.2 376.3", 151, 72, 87),
)
LEG_AND_ARM = (
    Stroke("M89.8 377.6L192.5 240", 172, 25, 48),
    Stroke("M120 235.5H280", 160, 50, 72),
)
# The turns: (from frame, to frame, from degrees, to degrees, curve). A curve is
# the two middle heights of a CSS cubic-bezier at 1/3 and 2/3 of the time.
TURNS = ((0, 52, 0, -1000, (0, 0.783)), (52, 120, -1000, -1440, (0.667, 1)))


def animation(frame: int | None = None) -> str:
    """One picture of the animation, or without a frame all of it, moved by CSS."""
    first, second = path_parts(Fx().path())
    masks, rules = [], []
    for name, strokes in (("x", BAR_AND_X), ("f", LEG_AND_ARM)):
        lines = []
        for n, stroke in enumerate(strokes):
            hidden = 0.0
            if frame is None:
                rules.append(
                    f"@keyframes {name}{n}{{0%,{percent(stroke.start)}"
                    f"{{stroke-dashoffset:{stroke.length}}}{percent(stroke.end)},to{{stroke-dashoffset:0}}}}"
                    f"#{name}{n}{{animation-name:{name}{n}}}"
                )
            else:
                done = (frame - stroke.start) / (stroke.end - stroke.start)
                hidden = stroke.length * (1 - min(1.0, max(0.0, done)))
            lines.append(
                f'<path id="{name}{n}" d="{stroke.line}" stroke-dasharray="{stroke.length}'
                f' {stroke.length + 9}" stroke-dashoffset="{number(hidden)}"/>'
            )
        masks.append(
            f'<mask id="{name}" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512">'
            f'<g fill="none" stroke="#fff" stroke-width="62">{"".join(lines)}</g></mask>'
        )
    turn = 0.0
    if frame is None:
        steps = [
            f"{percent(start)}{{transform:rotate({a}deg);"
            f"animation-timing-function:cubic-bezier(.333,{one},.667,{two})}}"
            for start, _, a, _, (one, two) in TURNS
        ]
        last = TURNS[-1]
        steps.append(f"{percent(last[1])},to{{transform:rotate({last[3]}deg)}}")
        rules.append(f"@keyframes turn{{{''.join(steps)}}}#turn{{animation-name:turn}}")
    else:
        for start, end, a, b, (one, two) in TURNS:
            if start <= frame <= end:
                t = (frame - start) / (end - start)
                turn = a + (b - a) * (3 * (1 - t) ** 2 * t * one + 3 * (1 - t) * t**2 * two + t**3)
    style = (
        f"<style>#turn,mask path{{animation:{SECONDS:.4g}s linear infinite}}"
        f"#turn{{transform-origin:256px 256px}}{''.join(rules)}"
        "@media(prefers-reduced-motion:reduce){#turn,mask path{animation:none}}</style>\n"
        if frame is None
        else ""
    )
    return (
        f'{style}{"".join(masks)}\n<g id="turn" transform="rotate({number(turn)} 256 256)">\n'
        f"{rim(231)}\n</g>\n{circle(231, DARK)}\n"
        f'<g fill="{WHITE}"><path mask="url(#x)" d="{first}"/><path mask="url(#f)" d="{second}"/></g>'
    )


def percent(frame: int) -> str:
    return f"{number(100 * frame / FRAMES)}%"


def path_parts(shapes: str) -> tuple[str, str]:
    first, second = shapes.split("Z")[:2]
    return first + "Z", second + "Z"
