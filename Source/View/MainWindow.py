from PyQt6.QtCore import *
from PyQt6.QtWidgets import *

from Config import *
from Globals import *
from Controller.HomeTabController import *
from Model.HomeTab import *
from View.BackgroundWorker import *

class MainWindow(QMainWindow):
	def __init__(self):
		super().__init__()
		super().setWindowTitle(WINDOW_TITLE)
		super().resize(WINDOW_WIDTH, WINDOW_HEIGHT)
		# Create multi-threading components
		self.__thread_pool = QThreadPool()
		# Create controllers
		self.__home_tab_controller = HomeTabController()
		# Create containers
		self.__main_container = QWidget()
		self.__main_banner = QWidget()
		self.__main_page_container = QStackedWidget()
		self.__home_page_container = QWidget()
		self.__home_page_tab_selector = QTabWidget()
		self.__settings_page_selector = QTabWidget() # Doesn't have container because it fills its area
		self.__home_page_tabs: list[QWidget] = list()
		self.__settings_general = QWidget()
		self.__settings_advanced = QWidget()
		self.__settings_general_left_column = QWidget()
		self.__settings_general_right_column = QWidget()
		self.__settings_advanced_left_column = QWidget()
		self.__settings_advanced_right_column = QWidget()
		# Initialise container collections
		self.__home_page_tabs.append(QWidget())
		# Create separators
		self.__settings_general_column_separator = QFrame()
		self.__settings_advanced_column_separator = QFrame()
		# Configure separators
		self.__settings_general_column_separator.setFrameShape(QFrame.Shape.VLine)
		self.__settings_advanced_column_separator.setFrameShape(QFrame.Shape.VLine)
		# Create layouts
		self.__main_layout = QGridLayout(self.__main_container)
		self.__main_banner_layout = QHBoxLayout(self.__main_banner)
		self.__home_page_layout = QGridLayout(self.__home_page_container)
		self.__home_button_layout = QGridLayout()
		self.__home_page_tab_layouts: list[QGridLayout] = list()
		self.__settings_general_layout = QGridLayout(self.__settings_general)
		self.__settings_advanced_layout = QGridLayout(self.__settings_advanced)
		self.__settings_general_left_layout = QGridLayout(self.__settings_general_left_column)
		self.__settings_general_right_layout = QGridLayout(self.__settings_general_right_column)
		self.__settings_advanced_left_layout = QGridLayout(self.__settings_advanced_left_column)
		self.__settings_advanced_right_layout = QGridLayout(self.__settings_advanced_right_column)
		# Configure layouts
		self.__main_banner_layout.setContentsMargins(0, 0, 0, 0)
		self.__settings_general_left_layout.setAlignment(
			Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
		self.__settings_general_right_layout.setAlignment(
			Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)
		self.__settings_advanced_left_layout.setAlignment(
			Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
		self.__settings_advanced_right_layout.setAlignment(
			Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)
		# Create GUI elements
		self.__main_page_selector = QComboBox()
		self.__add_tab_button = QPushButton("+")
		self.__start_button = QPushButton("Start")
		self.__cancel_button = QPushButton("Cancel")
		self.__clear_button = QPushButton("Clear")
		self.__settings_input_label_1 = QLabel("Setting 1:")
		self.__settings_input_label_2 = QLabel("Setting 2:")
		self.__settings_input_label_3 = QLabel("Setting 3:")
		self.__settings_input_label_4 = QLabel("Setting 4:")
		self.__settings_input_label_5 = QLabel("Setting 5:")
		self.__settings_input_label_6 = QLabel("Setting 6:")
		self.__settings_input_label_7 = QLabel("Setting 7:")
		self.__settings_input_label_8 = QLabel("Setting 8:")
		self.__settings_input_1 = QComboBox()
		self.__settings_input_2 = QComboBox()
		self.__settings_input_3 = QComboBox()
		self.__settings_input_4 = QComboBox()
		self.__settings_input_5 = QComboBox()
		self.__settings_input_6 = QComboBox()
		self.__settings_input_7 = QComboBox()
		self.__settings_input_8 = QComboBox()
		# Populate GUI element collections
		self.__input_text_items: list[QPlainTextEdit] = list()
		# TODO!: Move output text ABOVE tab widget (and make it a singleton)
		self.__output_text_items: list[QPlainTextEdit] = list()
		# Configure GUI elements
		#---- MAIN BANNER (start)
		#---- The page banner's height is determined by the tallest widget that it contains,
		#---- which in turn dictates the main banner's height.
		#---- Therefore, all visible elements inside the banner must have the same height.
		self.__main_page_selector.addItems([
			MAIN_PAGE.HOME.value,
			MAIN_PAGE.SETTINGS.value
		])
		self.__main_page_selector.setFixedWidth(MAIN_PAGE_SELECTOR_WIDTH)
		self.__main_page_selector.setFixedHeight(MAIN_BANNER_ITEM_HEIGHT)
		#---- MAIN BANNER (end)
		#---- PAGE SELECTORS (start)
		self.__home_page_tab_selector.setTabsClosable(True)
		self.__home_page_tab_selector.setUsesScrollButtons(True)
		self.__home_page_tab_selector.setCornerWidget(self.__add_tab_button, Qt.Corner.TopRightCorner)
		self.__settings_page_selector.addTab(self.__settings_general, SETTINGS_PAGE.GENERAL.value)
		self.__settings_page_selector.addTab(self.__settings_advanced, SETTINGS_PAGE.ADVANCED.value)
		#---- PAGE SELECTORS (end)
		self.__settings_input_1.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_2.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_3.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_4.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_5.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_6.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_7.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_8.setFixedWidth(SETTINGS_INPUT_WIDTH)
		self.__settings_input_1.addItems([
			"Value 1A",
			"Value 1B",
			"Value 1C"
		])
		self.__settings_input_2.addItems([
			"Value 2A",
			"Value 2B",
			"Value 2C"
		])
		self.__settings_input_3.addItems([
			"Value 3A",
			"Value 3B",
			"Value 3C"
		])
		self.__settings_input_4.addItems([
			"Value 4A",
			"Value 4B",
			"Value 4C"
		])
		self.__settings_input_5.addItems([
			"Value 5A",
			"Value 5B",
			"Value 5C"
		])
		self.__settings_input_6.addItems([
			"Value 6A",
			"Value 6B",
			"Value 6C"
		])
		self.__settings_input_7.addItems([
			"Value 7A",
			"Value 7B",
			"Value 7C"
		])
		self.__settings_input_8.addItems([
			"Value 8A",
			"Value 8B",
			"Value 8C"
		])
		# Connect GUI element signals
		self.__main_page_selector.currentTextChanged.connect(self.selectMainPage)
		self.__home_page_tab_selector.tabCloseRequested.connect(self.removeHomeTab)
		self.__add_tab_button.clicked.connect(self.addHomeTab)
		self.__start_button.clicked.connect(self.startProcessing)
		self.__cancel_button.clicked.connect(self.cancelProcessing)
		self.__clear_button.clicked.connect(self.clearAllText)
		# Add elements to layouts
		self.__main_layout.addWidget(self.__main_banner, 										0, 0, 1, 1)
		self.__main_layout.addWidget(self.__main_page_container,								1, 0, 1, 1)
		self.__main_banner_layout.addStretch() # Add space to shift subsequent items across
		self.__main_banner_layout.addWidget(self.__main_page_selector)
		self.__home_button_layout.addWidget(self.__start_button, 								0, 0, 1, 1)
		self.__home_button_layout.addWidget(self.__cancel_button,								0, 1, 1, 1)
		self.__home_button_layout.addWidget(self.__clear_button, 								0, 2, 1, 1)
		self.__settings_general_layout.addWidget(self.__settings_general_left_column,			0, 0, 1, 1)
		self.__settings_general_layout.addWidget(self.__settings_general_column_separator,		0, 1, 1, 1)
		self.__settings_general_layout.addWidget(self.__settings_general_right_column,			0, 2, 1, 1)
		self.__settings_advanced_layout.addWidget(self.__settings_advanced_left_column,			0, 0, 1, 1)
		self.__settings_advanced_layout.addWidget(self.__settings_advanced_column_separator,	0, 1, 1, 1)
		self.__settings_advanced_layout.addWidget(self.__settings_advanced_right_column,		0, 2, 1, 1)
		self.__settings_general_left_layout.addWidget(self.__settings_input_label_1,			0, 0, 1, 1)
		self.__settings_general_left_layout.addWidget(self.__settings_input_label_2,			1, 0, 1, 1)
		self.__settings_general_left_layout.addWidget(self.__settings_input_1,					0, 1, 1, 1)
		self.__settings_general_left_layout.addWidget(self.__settings_input_2,					1, 1, 1, 1)
		self.__settings_general_right_layout.addWidget(self.__settings_input_label_3,			0, 0, 1, 1)
		self.__settings_general_right_layout.addWidget(self.__settings_input_label_4,			1, 0, 1, 1)
		self.__settings_general_right_layout.addWidget(self.__settings_input_3,					0, 1, 1, 1)
		self.__settings_general_right_layout.addWidget(self.__settings_input_4,					1, 1, 1, 1)
		self.__settings_advanced_left_layout.addWidget(self.__settings_input_label_5,			0, 0, 1, 1)
		self.__settings_advanced_left_layout.addWidget(self.__settings_input_label_6,			1, 0, 1, 1)
		self.__settings_advanced_left_layout.addWidget(self.__settings_input_5,					0, 1, 1, 1)
		self.__settings_advanced_left_layout.addWidget(self.__settings_input_6,					1, 1, 1, 1)
		self.__settings_advanced_right_layout.addWidget(self.__settings_input_label_7,			0, 0, 1, 1)
		self.__settings_advanced_right_layout.addWidget(self.__settings_input_label_8,			1, 0, 1, 1)
		self.__settings_advanced_right_layout.addWidget(self.__settings_input_7,				0, 1, 1, 1)
		self.__settings_advanced_right_layout.addWidget(self.__settings_input_8,				1, 1, 1, 1)
		# Add child layouts to parent layouts
		self.__home_page_layout.addLayout(self.__home_button_layout,							0, 0, 1, 1)
		self.__home_page_layout.addWidget(self.__home_page_tab_selector,						1, 0, 1, 1)
		# Add pages to containers
		self.__main_page_container.addWidget(self.__home_page_container)
		self.__main_page_container.addWidget(self.__settings_page_selector)
		# Add containers to window
		self.setCentralWidget(self.__main_container)
		# Initialise states
		self.__current_main_page = MAIN_PAGE.HOME
		self.__main_page_container.setCurrentWidget(self.__home_page_container)
		self.__current_state = WINDOW_STATE.RESTING
		self.addHomeTab()
		self.__next_tab_index = self.__home_tab_controller.getNextIndex()
		self.refreshDisplay()
		# GUI signals must be connected to page refresh AFTER page state is initialised,
		# otherwise page refresh could be triggered during GUI element initialisation
		# (resulting in undefined behaviour).
		self.__home_page_tab_selector.currentChanged.connect(self.refreshDisplay)

	def getAndValidateHomeTabIndex(self)->int|None:
		home_tab_index = self.__home_page_tab_selector.currentIndex()
		if home_tab_index >= 0 and \
			home_tab_index < len(self.__input_text_items) and \
			home_tab_index < len(self.__output_text_items):
			return home_tab_index
		else:
			WARNING(SOURCE.MAIN_WINDOW,
			    f"Invalid home tab index detected: {home_tab_index}")
			return None

	def homeTabIndexIsValid(self, index):
		return index >= 0 and \
			index < len(self.__input_text_items) and \
			index < len(self.__output_text_items)

	def addHomeTab(self):
		new_tab_name = self.__home_tab_controller.addTab()
		new_tab_widget = QWidget()
		new_tab_layout = QGridLayout(new_tab_widget)
		self.__home_page_tabs.append(new_tab_widget)
		self.__home_page_tab_layouts.append(new_tab_layout)
		self.__home_page_tab_selector.addTab(new_tab_widget, new_tab_name)
		# Create GUI elements
		new_input_label = QLabel("Input:")
		new_output_label = QLabel("Output:")
		new_input_text = QPlainTextEdit()
		new_output_text = QPlainTextEdit()
		# Add GUI elements to collections
		self.__input_text_items.append(new_input_text)
		self.__output_text_items.append(new_output_text)
		# Configure GUI elements
		new_output_text.setReadOnly(True)
		# Add elements to layouts
		new_tab_layout.addWidget(new_input_label,				0, 0, 1, 1)
		new_tab_layout.addWidget(new_input_text, 				1, 0, 1, 1)
		new_tab_layout.addWidget(new_output_label,				3, 0, 1, 1)
		new_tab_layout.addWidget(new_output_text,				4, 0, 1, 1)
		# Connect input signals
		new_input_text.textChanged.connect(self.refreshDisplay)
		new_output_text.textChanged.connect(self.refreshDisplay)

	def removeHomeTab(self, index):
		# TODO!: Finish this (don't forget to disconnect widget signals)
		self.__home_tab_controller.removeTab(index)
		pass

	def startProcessing(self):
		current_tab_index = self.getAndValidateHomeTabIndex()
		if current_tab_index is None:
			ERROR(SOURCE.MAIN_WINDOW,
			    f"Unable to start processing due to invalid home tab index: {current_tab_index}")
			return
		self.setState(WINDOW_STATE.RUNNING)
		self.__output_text_items[current_tab_index].setPlainText(EMPTY_STRING)
		inputText = self.__input_text_items[current_tab_index].toPlainText()
		self.__backgroundWorker = BackgroundWorker(inputText)
		self.__backgroundWorker.signals.update.connect(self.updateOutput)
		self.__backgroundWorker.signals.finished.connect(self.finishProcessing)
		self.__thread_pool.start(self.__backgroundWorker)
	
	def finishProcessing(self):
		self.setState(WINDOW_STATE.RESTING)

	def cancelProcessing(self):
		self.setState(WINDOW_STATE.RESTING)
		self.__backgroundWorker.stop()
		current_tab_index = self.getAndValidateHomeTabIndex()
		if current_tab_index is not None:
			self.__output_text_items[current_tab_index].clear()
		else:
			ERROR(SOURCE.MAIN_WINDOW,
				f"Unable to clear output text (after processing cancellation) due to invalid home tab index: {current_tab_index}")

	def clearAllText(self):
		current_tab_index = self.getAndValidateHomeTabIndex()
		if current_tab_index is None:
			ERROR(SOURCE.MAIN_WINDOW,
			    f"Unable to clear all text, due to invalid home tab index: {current_tab_index}")
			return
		self.__input_text_items[current_tab_index].clear()
		self.__output_text_items[current_tab_index].clear()

	def updateOutput(self, newOutput):
		current_tab_index = self.getAndValidateHomeTabIndex()
		if current_tab_index is None:
			ERROR(SOURCE.MAIN_WINDOW,
				f"Unable to clear output text due to invalid home tab index: {current_tab_index}")
			return
		self.__output_text_items[current_tab_index].setPlainText(newOutput)

	def selectMainPage(self, pageName):
		try:
			self.__current_main_page = MAIN_PAGE(pageName)
			if self.__current_main_page == MAIN_PAGE.HOME:
				self.__main_page_container.setCurrentWidget(self.__home_page_container)
			elif self.__current_main_page == MAIN_PAGE.SETTINGS:
				self.__main_page_container.setCurrentWidget(self.__settings_page_selector)
			else:
				ERROR(SOURCE.MAIN_WINDOW,
				    f"Unsupported main page selected: {pageName}")
		except ValueError:
			ERROR(SOURCE.MAIN_WINDOW,
			    f"Invalid main page name provided for page selection: {pageName}")

	def setState(self, newState):
		self.__current_state = newState
		self.refreshDisplay()

	def refreshDisplay(self):
		if self.__current_state == WINDOW_STATE.RUNNING:
			for input_text in self.__input_text_items:
				input_text.setReadOnly(True)
			self.__home_page_tab_selector.setTabsClosable(False)
			self.__home_page_tab_selector.setEnabled(False)
			self.__main_page_selector.setEnabled(False)
			self.__start_button.setEnabled(False)
			self.__cancel_button.setEnabled(True)
			self.__clear_button.setEnabled(False)
		elif self.__current_state == WINDOW_STATE.RESTING:
			for input_text in self.__input_text_items:
				input_text.setReadOnly(False)
			self.__home_page_tab_selector.setTabsClosable(True)
			self.__home_page_tab_selector.setEnabled(True)
			self.__main_page_selector.setEnabled(True)
			self.__cancel_button.setEnabled(False)
			current_tab_index = self.getAndValidateHomeTabIndex()
			if current_tab_index is not None:
				input_text_is_not_empty = self.__input_text_items[current_tab_index].toPlainText() != EMPTY_STRING
				output_text_is_not_empty = self.__output_text_items[current_tab_index].toPlainText() != EMPTY_STRING
				self.__start_button.setEnabled(input_text_is_not_empty)
				self.__clear_button.setEnabled(input_text_is_not_empty or output_text_is_not_empty)
			else:
				ERROR(SOURCE.MAIN_WINDOW,
					f"Invalid current tab index (during refresh): {current_tab_index}")
		else:
			WARNING(SOURCE.MAIN_WINDOW,
			    f"Unsupported window state detected (during refresh): {self.__current_state}")