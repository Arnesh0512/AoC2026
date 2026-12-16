str = "bvboobvrobrovvvyvrorovrobrooyvvyboorbybbyrrorvoorobboryorbyrvvvbovvboovvrobrovooyrvbvboorrvvyybvvrobyroyrrvvvorobororrrobvyovobyryrroovvorobooyororoyoooryrbvobroyyoovorrbroryryoyvbvoryvvovvoovoryooorbvorryoovvvovoooyoyrvoyybvoboooorrrbrborrrrroyoooryvorryyvrvrovvvorovorvorrrrroyroyobvvvobryyovyyrrbyrbyorrrooyryyoovobbrrooovorovvbbbrrboovybvyoyrrorobobvrbvoorroyoorrvrrrvrvrooroorvvrobvvoobvvoovyvyyorrobvrovyroovovovrorvvorbvovbrovvrorovoryvvoorvovrrovbvbbyvbrborrrborbvrbrorvovrrbrvrvrvoorbbvrobvobvoroorrooorbrovoobooybobvvbyyrvovvrvrvoovoroobrrrryovrooyrvvrryrvrrrovovoborvyvbooooooryroybryrovvyobrboboorvryyvbobvrrrooroovbybbvorobboooryobvorovroorrvroyobvvoovobooooroyoyovrboobovrvybyrroryoryyyooovvyoovrrroyovvobvobvrvbvbbvbvvroyboororooyrvvorrvyybyrorovyrvooorrovbovybboovrboovvvrvborrorvvrorobvrboybovvoobvvoovyryryyyorvrvovvbrvovbvybbvvvbrvvovvvorbbrorrryvrbooyybyoovrvbyvboovorvbborvoobvoovrrvrvrrbrvbbovryrbvvooovroorovroyborbrrorvyvrrbbrbvvrrvyobryovrbyvrrrooo"
str_map = {"r":0, "o":0, "y":0, "g":0, "b":0, "v":0}
total = 0
for i in str:
    str_map[i]+=1
    total+=1
print(str_map,total)    

map = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
sequence = "roygbv"

current = 0
sum1 = 0

for i in range(total):
    current_char = sequence[current]
    j = current
    for k in range(6):
        if str_map[sequence[j]] > 0:
            next = j
            if(next <= current):
                next+=6
            sum1 += (next - current)
            current = j
            str_map[sequence[j]] -= 1
            break
        j = (j-1)%6    
    
    
    
    
    
print(sum1)    
    
    