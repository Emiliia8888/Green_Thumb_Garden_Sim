class Plant: #общий класс
    def __init__(self, name):
        self.name = name #имя растения
        self.health = 15 #состоянее
        self.hydration = 10 #уровень води

    def lose_hydration(self):
        self.hydration -= 1 # Уменьшаем уровень воды каждый день

    def water (self):
        self.hydration += 2 # Полив увеличивает воду

    def prune (self):
        self.health += 2  # Увеличивает здоровье

    def status (self):
        if self.hydration <= 0: #показывает статус расстений
            return "Dead"
        elif self.hydration <= 3:
            return "Wilting"
        else:
            return "Happy"


class Succulent(Plant):
    def lose_hydration(self):
        self.hydration -= 0.5 #теряем воду медленно


class TropicalFern(Plant):
    def lose_hydration(self):
        self.hydration -= 2 #теряем воду быстро


class GardenGame:
    def __init__(self, name):
        self.plants = [Succulent("Aloe"), TropicalFern("Fern")]
        self.energy = 3 #енергия игрока


    def show_status(self):
        print("___ Garden Status ___")
        for plant in self.plants:
            print(
                plant.name,
                "| Status:", plant.status(),
                "| Health:", plant.health,
                "| Hydration:", plant.hydration
            )


    def next_day(self):
        print( f"___Next Day ___")
        self.energy += 3 #востанавливаем енергию
        for plant in self.plants:
            plant.lose_hydration() #все расстения теряют воду
            if plant.status == ("Happy"):
                plant.health +=1 #рост
            elif plant.status == ("Wilting"):
                plant.hydration -= 1


    def play(self):
        while True:
            self.show_status()

            if self.energy <= 0:
                self.next_day()
                continue

            action = input(f"Choose action ( water/prune/next/exit):" ).lower()
            if action == "exit":
                break

            elif action == "next":
                self.next_day()


            elif action in ["water", "prune"]:
                plant_name = input("Plant name: ")


                for plant in self.plants:
                    if plant.name.lower () == plant_name.lower():
                        if action == "water" and self.energy <= 1:
                            plant.water ()
                            self.energy -= 1
                        elif action == "prune" and self.energy >= 2:
                            if action == "water" and self.energy >= 1:
                                plant.water ()
                                self.energy -= 1
                            elif action == "prune" and self.energy >= 2:
                                plant.prune ()
                                self.energy -= 1
                            break
                    else:
                        print("немає рослини")
            else:
                print ("Тщту")


game = GardenGame("Garden")
game.play()




