"""4.5 The Ribbon That Grew Overnight: each number of the tale."""

CM = 100                                                     # centimetres in a metre
METRES, LETTER = 25, 2500                                    # Yola's order, and the number in the letter
TOWER = 120                                                  # metres from the foot to the lamp
BILL, NOTE, COIN = 2500, 100, 10                             # shells

NOTES, COINS = BILL // NOTE, BILL // COIN
OLIVER = 130                                                 # centimetres

if __name__ == '__main__':
    assert METRES * CM == LETTER and LETTER // CM == METRES and LETTER % CM == 0
    assert 20 * TOWER == 2400 < LETTER < 21 * TOWER          # twenty times up, and a little more
    assert (NOTES, COINS) == (25, 250) and NOTES * NOTE == COINS * COIN == BILL
    assert CM < OLIVER < 2 * CM
    # Now you: rooms and things in the table
    assert (4 * CM, 2 * CM, 100 // CM, 700 // CM) == (400, 200, 1, 7)
    # Think about it, For the grown-up
    assert TOWER * CM == 12000 and 900 // CM == 9 and 3 * CM == 300 and 30 < CM and 5 * CM == 500
    assert 6 * CM == 600 and 60 < CM
    print('4.5 holds')
