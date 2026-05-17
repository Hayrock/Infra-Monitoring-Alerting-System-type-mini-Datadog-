
PT := python
NAME_VENV := Infra_VENV
VENV := ${NAME_VENV}/bin/activate
IS_EXIST := $(shell cat .state)


help:
	@echo "make install: Install Virtual Environnement on computer."
	@echo "make run: Run program in Virtual Environnement."
	@echo "make all: Install and run progra in Virtual Environnement."
	@echo "make debug: Launch program in debug mode"
	@echo "make test: Execute test 'Pytest'."
	@echo "make lint: Run flake8, mypy, ruff and pylint."
	@echo "make re: Reinstall all."
	@echo "make clean: Clean all cache."
	@echo "make freeze: Update requirements.txt."

install:
	@echo "[INFO] - Initializing Virtual Environnement..."; \
	${PT} -m venv ${NAME_VENV}; \
	if [ -d $${NAME_VENV} ]; then \
		echo "[INFO] - Virtual Environnement was created !"; \
		echo "true" > .venv_state; \
	else \
		echo "[ALERT] - Virtual Environnement cannot be created."; \
		echo "false" > .venv_state; \
	fi; \
	echo "${IS_EXIST}"

run: install
	echo $$IS_EXIST; \
	if [ "$$IS_EXIST" = "false" ]; then \
		@echo "Do you want launch program without Virtual Environnement ?"; \
		while true; do \
			read -p ">>> " ANSWER; \
			echo ""; \
			if [ "$$ANSWER" = "y" ]; then \
				echo "[INFO] - Launching program without Virtual Environnement."; \
				source ${VENV} && pip install -r requirements.txt; \
				echo ""; \
				echo "\====\ |RUNNING| /====/"; \
				echo "You're actually in $$(${NAME_VENV}/bin/python -c "import sys; print(sys.prefix)")"; \
				echo ""; \
				python agent/monitor.py; \
				break; \
			elif [ "$$ANSWER" = "N" ]; then \
				echo "[INFO] - Program retrying to launch installation." ${install}; \
				break; \
			else \
				echo "[ERROR] - Unrecognize answer."; \
			fi; \
		done; \
	fi

all: install, run

debug: install
	${python}

test:

lint:

re:

clean:

freeze:



