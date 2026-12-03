import argparse
import re
from aoctools import *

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
    grid = {
      (row, col): char
      for row, line in enumerate(self.lines)
      for col, char in enumerate(line)
    }

    only_trees = {k:v for k,v in grid.items() if v == '#'}

    width = len(self.lines[0])
    height = len(self.lines)
    box_count = 0

    trees = set(only_trees)

    for row, col in trees:

      max_box = min(height - row, width - col)

      for size in range(1, max_box):
        if ((row,col+size) in trees and
            (row + size, col) in trees and
            (row + size, col + size) in trees):

          box_count += 1



    return box_count
  
  def part2(self):
    pass
  
if __name__ == '__main__':
  parser = argparse.ArgumentParser('Solution file')
  parser.add_argument('-part', required=True, type=int, help='Part (1/2)')
  parser.add_argument('-test', required=True, type=str, help='Test mode (True/False)')
  args = parser.parse_args()
  test = True if args.test in ['True','true'] else False
  solution = Solution(test=test)
  result = solution.part1() if args.part == 1 else solution.part2()
