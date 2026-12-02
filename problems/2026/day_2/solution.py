import argparse
import re

class Solution:
  filename_real_input = 'real_input.txt'
  filename_test_input = 'test_input.txt'
  
  @staticmethod
  def get_nums(string: str) -> list[int]:
    return list(map(int, re.findall(r'[-+]?\d+', string)))
  
  def __init__(self, test=False):
    self.filename = self.filename_test_input if test else self.filename_real_input
    self.file = open(self.filename,'r').read()
    self.lines = self.file.splitlines()
    
  def part1(self):
    move_dict = {'r':0,'o':1,'y':2, 'g':3,'b':4,'v':5}

    current = 'r'
    count = 0

    for char in list(self.file.strip('/n')):
      if move_dict[char] > move_dict[current]:
        count += move_dict[char] - move_dict[current]
        print(current, char, count)
        current = char
      elif move_dict[char] < move_dict[current]:
        count += (6-move_dict[current])+move_dict[char]
        print(current, char, count)
        current = char
      elif move_dict[char] == move_dict[current]:
        count += 6
        print(current, char, count)

    return count
  
  def part2(self):

    length = len(list(self.file.strip('/n')))
    return (length * 6 -5)

  
if __name__ == '__main__':
  parser = argparse.ArgumentParser('Solution file')
  parser.add_argument('-part', required=True, type=int, help='Part (1/2)')
  parser.add_argument('-test', required=True, type=str, help='Test mode (True/False)')
  args = parser.parse_args()
  test = True if args.test in ['True','true'] else False
  solution = Solution(test=test)
  result = solution.part1() if args.part == 1 else solution.part2()
