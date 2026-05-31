PT := python
NAME_VENV := Infra_VENV
VENV := ${NAME_VENV}/bin/activate

LOG_INFO = echo -e "\033[1;34m[INFO]\033[0m"
LOG_OK = echo -e "\033[1;32m[OK]\033[0m"
LOG_ERR = echo -e "\033[1;31m[ERR]\033[0m"

MAKEFLAGS += --no-print-directory

help:
	@echo "make install: Install Virtual Environnement on computer."
	@echo "make run: Run program in Virtual Environnement."
	@echo "make all: Install and run progra in Virtual Environnement."
	@echo "make debug: Launch program in debug mode"
	@echo "make test: Execute test 'Pytest'."
	@echo "make lint: Run flake8, flake8-docstring, mypy --strict and pylint."
	@echo "make re: Reinstall all."
	@echo "make clean: Clean all cache."
	@echo "make freeze: Update requirements.txt."

install:
	@${LOG_INFO} "Initializing Virtual Environment..."
	@${PT} -m venv ${NAME_VENV}
	@if [ -f "${NAME_VENV}/bin/activate" ]; then \
		${LOG_OK} "Virtual Environment was created!"; \
	else \
		${LOG_ERR} "Virtual Environment cannot be created."; \
	fi

run: install
	@if [ -f "${NAME_VENV}/bin/activate" ]; then \
		${LOG_INFO} "Launching program with Virtual Environnement."; \
		. ${VENV} && pip install -r requirements.txt; \
		echo ""; \
		echo "==== RUNNING ===="; \
		echo "You're actually in $$(${NAME_VENV}/bin/python -c 'import sys; print(sys.prefix)')"; \
		echo ""; \
		python agent/monitor.py; \
	else \
			${LOG_INFO} "Do you want launch program without Virtual Environnement ? [y/N]"; \
		while true; do \
			read -p ">>> " ANSWER; \
			echo ""; \
			if [ "$$ANSWER" = "y" ]; then \
				${LOG_INFO} "Launching program without Virtual Environnement."; \
				. ${VENV} && pip install -r requirements.txt; \
				echo ""; \
				echo "\====\ |RUNNING| /====/"; \
				echo "You're actually in $$(${NAME_VENV}/bin/python -c 'import sys; print(sys.prefix)')"; \
				echo ""; \
				python agent/monitor.py; \
				break; \
			elif [ "$$ANSWER" = "N" ]; then \
				${LOG_INFO} "Program retrying to launch installation."; \
				$(MAKE) install; \
				$(MAKE) run; \
				break; \
			else \
				${LOG_ERR} "Unrecognize answer."; \
			fi; \
		done; \
	fi

all: install run

debug: install
	${python}

test:

lint: install
	@${LOG_INFO} "Running Flake8 and Flake8-docstring."
	@flake8 agent/*.py
	@flake8 --docstrings-convention pep257 agent/*.py
	@echo ""

	@${LOG_INFO} "Running mypy --strict."
	@mypy --strict agent/*.py
	@echo ""

	@${LOG_INFO} "Running pylint."
	@pylint agent/*.py
	@echo ""

	@${LOG_OK} "All test passed."

clean:
	@${LOG_INFO} "Cleanning all cache files."
	@find . \( -type d -name "__pycache__" -o -name ".mypy_cache" \) -exec rm -rf {} +
	@${LOG_OK} "All cache was clear."
	@echo ""

fclean: clean
	@${LOG_INFO} "Erase all file and put back project as in origine."
	@rm -rf app_logs.log ${NAME_VENV}
	@${LOG_OK} "Project was renitialize."
	@echo ""

re:
	@${LOG_INFO} "Rebuild project from scratch."
	@$(MAKE) fclean
	@$(MAKE) all
	@${LOG_OK} "Building was finish."

freeze:



