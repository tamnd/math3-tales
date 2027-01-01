"""The numbers of S4 6.6: 150 people and 32 seats, 500 stickers, 200 eggs, and the days of a year."""
import datetime

if __name__ == '__main__':
    assert [32 * i for i in range(1, 6)] == [32, 64, 96, 128, 160] and divmod(150, 32) == (4, 22) and 4 * 32 + 22 == 150
    assert 4 * 32 < 150 <= 5 * 32 and 32 - 22 == 10 and 22 + 2 + 1 == 25 and 32 - 25 == 7
    assert divmod(500, 12) == (41, 8) and 41 * 12 == 492 and 492 + 8 == 500 and 12 - 8 == 4 and 41 * 12 < 500 <= 42 * 12
    assert divmod(200, 12) == (16, 8) and 16 * 12 < 200 <= 17 * 12
    assert divmod(365, 7) == (52, 1)
    first, last = datetime.date(2027, 1, 1), datetime.date(2027, 12, 31)
    assert first.weekday() == last.weekday() == 4 and (last - first).days == 364
    print('6.6 holds')
