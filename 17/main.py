    
hundred = (999 - 100 + 1) * len("hundred")
ands = (9 * 99) * len("and")
ones = (9 * 10 + 100 + 1) * len("one")
twos = (9 * 10 + 100) * len("two")
threes = (9 * 10 + 100) * len("three")
fours = (9 * 10 + 100) * len("four")
fives = (9 * 10 + 100) * len("five")
sixs = (9 * 10 + 100) * len("six")
sevens = (9 * 10 + 100) * len("seven")
eights = (9 * 10 + 100) * len("eigth")
nines = (9 * 10 + 100) * len("nine")
twentys = (10 * 10) * len("twenty")
thirty = (10 * 10) * len("thirty")
fourty = (10 * 10) * len("forty")
fifty = (10 * 10) * len("fifty")
sixty =  (10 * 10) * len("sixty")
seventy =  (10 * 10) * len("seventy")
eighty =  (10 * 10) * len("eighty")
ninety =  (10 * 10) * len("ninety")
ten = 10 * len("ten")
eleven = 10 * len("eleven")
twelve = 10 * len("twelve")
thirteen = 10 * len("thirteen")
fourteen = 10 * len("fourteen")
fifteen = 10 * len("fifteen")
sixteen = 10 * len("sixteen")
seventeen = 10 * len("seventeen")
eighteen = 10 * len("eighteen")
nineteen = 10 * len("nineteen")

total = hundred + ands + ones + twos + threes + fours + fives + sixs + sevens + eights+ nines+ ten + eleven + twelve + thirteen 
total +=  fourteen + fifteen + sixteen + seventeen + eighteen + nineteen
total += twentys + thirty + fourty + fifty + sixty + seventy + eighty + ninety + len("thousand")
print (total)



