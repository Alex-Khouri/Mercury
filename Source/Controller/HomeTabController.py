from Config import *
from Globals import *

from Model.HomeTab import *

class HomeTabController:
	def __init__(self):
		self.__tabs: dict[str, HomeTab] = dict()
		self.__ordered_tabs: list[HomeTab] = list()
		# NB: Indices and labels may not match (see below)
		self.__next_index = 0	# Increments with addition and DOES decrement with removal
		self.__next_label = 1	# Increments with addition but DOESN'T decrement with removal

	def getTabs(self):
		return self.__ordered_tabs

	def getTab(self, tabName:str):
		return self.__tabs.get(tabName, None)

	def getTab(self, tabIndex:int):
		if (tabIndex < 0 or tabIndex >= len(self.__ordered_tabs)):
			ERROR(SOURCE.HOME_TAB_CONTROLLER,
			    f"Unable to retrieve tab using invalid index: {tabIndex}")
			return None
		return self.__ordered_tabs[tabIndex]

	def getNextIndex(self):
		return self.__next_index

	def getNextLabel(self):
		return self.__next_label

	def addTab(self)->str|None:
		newTabName = f"[ {self.__next_label} ]"
		if newTabName in self.__tabs:
			ERROR(SOURCE.HOME_TAB_CONTROLLER,
			    f"Unable to add '{newTabName}' tab, as it already exists in collection")
			return None
		newTab = HomeTab(newTabName)
		self.__tabs[newTabName] = newTab
		self.__ordered_tabs.append(newTab)
		self.__next_index += 1
		self.__next_label += 1
		return newTabName

	def removeTab(self, tabIndex:int):
		# TODO!: Update this to find tab using index (rather than name)
		removedTab = self.__tabs.pop(tabName, None)
		if removedTab == None:
			ERROR(SOURCE.HOME_TAB_CONTROLLER,
				f"Unable to remove '{tabName}' tab, as it doesn't exist in collection")
			return
		try:
			self.__ordered_tabs.remove(removedTab)
			self.__next_index -= 1
		except Exception as e:
			ERROR(SOURCE.HOME_TAB_CONTROLLER,
				f"Unable to remove '{tabName}' tab, due to runtime exception:\n{e}")

	def setTabName(self, currentName:str, newName:str):
		targetTab = self.__tabs.get(currentName, None)
		if targetTab == None:
			ERROR(SOURCE.HOME_TAB_CONTROLLER,
				f"Unable to rename {currentName} tab, as no tab with that name exists")
			return
		targetTab.setName(newName, SOURCE.HOME_TAB_CONTROLLER)