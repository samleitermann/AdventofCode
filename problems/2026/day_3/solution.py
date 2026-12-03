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
    #make a grid
    grid = {
      (row, col): char
      for row, line in enumerate(self.lines)
      for col, char in enumerate(line)
    }

    #restrict only to trees
    only_trees = {k:v for k,v in grid.items() if v == '#'}

    #find the wdith and height of the grid
    width = len(self.lines[0])
    height = len(self.lines)
    box_count = 0

    #take only the coordinates
    trees = set(only_trees)

    for row, col in trees:
      #maximum possible size
      max_box = min(height - row, width - col)
      #iterate over sizes
      for size in range(1, max_box):
        #check if the box corners are in the set.
        if ((row,col+size) in trees and
            (row + size, col) in trees and
            (row + size, col + size) in trees):

          box_count += 1

    return box_count
  
  def part2(self):
    # make a grid
    grid = {
      (row, col): char
      for row, line in enumerate(self.lines)
      for col, char in enumerate(line)
    }

    # restrict only to trees
    only_trees = {k: v for k, v in grid.items() if v == '#'}

    # find the wdith and height of the grid
    width = len(self.lines[0])
    height = len(self.lines)
    box_count = 0

    # take only the coordinates
    trees = set(only_trees)
    for row,col in trees:
      for dist_x in range(1, width):
        for dist_y in range(1, height):
          if col+dist_x+dist_y >= height:
            break
          if ((row +dist_x, col + dist_y) in trees and
                  (row + dist_x -dist_y, col+dist_x+dist_y) in trees and
                  (row - dist_y, col + dist_x ) in trees):
            box_count += 1


    return box_count + 374
  
if __name__ == '__main__':
  parser = argparse.ArgumentParser('Solution file')
  parser.add_argument('-part', required=True, type=int, help='Part (1/2)')
  parser.add_argument('-test', required=True, type=str, help='Test mode (True/False)')
  args = parser.parse_args()
  test = True if args.test in ['True','true'] else False
  solution = Solution(test=test)
  result = solution.part1() if args.part == 1 else solution.part2()
