# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 18:56:39 2026

@author: Jad.ayoub
"""

class Garage:
    def __init__(self, name, cars):
        self.name = name
        self.__cars = cars
        self.__open = False
        self.__moves = 0
    def get_cars(self):
        return self.__cars
    def get_moves(self):
        return self.__moves
    def is_open(self):
        return True if self.__open == True else False
    def open_door(self):
        if self.is_open():
            print('Already open.')
        else:
            self.__open = True
            print('Door open.')
    def close_door(self):
        if self.__open == False:
            print('Already closed.')
        else:
            self.__open = False
            print('Door closed.')
    def __str__(self):
        s = ''
        if self.is_open():
            s = 'open'
        else:
            s = 'closed'
        return 'Garage ' + self.name + ': ' + str(self.__cars) + ' cars, ' + s
    def __door_ok(self):
        return True if self.is_open() else False
    def __space_ok(self, n):
        f =  6 - self.__cars
        if n <= f:
            return True
        return False
    def __cars_ok(self, n):
        return True if n <= self.__cars else False
    def __ready_in(self, n):
        if self.__space_ok(n) and self.__door_ok():
            return True
        return False
    def can_enter(self, n):
        return self.__ready_in(n)
    def enter(self, n):
        if n <= 0:
            print('Invalid number.')
        elif not self.is_open():
            print('Door closed.')
        elif not self.can_enter(n):
            print('Garage full.')
        else:
            self.__cars += n
            self.__moves += 1
            print(f'In: {n} car(s).')
    def leave(self, n):
        if n <= 0:
            print('Invalid number.')
        elif not self.is_open():
            print('Door closed.')
        elif not self.__cars_ok(n):
            print('Not enough cars.')
        else:
            self.__cars -= n
            self.__moves += 1
            print(f'Out: {n} car(s).')
            
def main():
    g = Garage("G1", 2)
    print(g)
    print(g.is_open())
    print(g.get_cars())
    print(g.get_moves())
    g.close_door()
    g.open_door()
    g.open_door()
    print(g)
    print(g.can_enter(1))
    print(g.can_enter(5))
    g.enter(1)
    print(g.get_cars())
    print(g.get_moves())
    g.enter(4)
    g.enter(0)
    g.leave(10)
    g.leave(2)
    print(g.get_cars())
    g.leave(2)
    g.close_door()
    g.enter(1)
    g.open_door()
    g.open_door()
    print(g.get_moves())
    print(g)
main()

               