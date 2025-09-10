
velocity = int(input("Bitte geben Sie eine Geschwindigkeit ein: "))
brake_distance = ( velocity / 10 ) * 3
reaction_time =( velocity / 10) * (velocity / 10)
stopping_time = reaction_time + brake_distance



print(f"""Bei einer Geschwindigkeit von {velocity}km/h
    haben Sie einen Bremsweg von {int(brake_distance)}m, 
    einen Reaktionsweg von {int(reaction_time)}m 
    und einen Anhalteweg von {int(stopping_time)}m.""")