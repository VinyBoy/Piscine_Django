import sys
import settings
import os


def create_html_model(output_path: str, content : str):
	"""Create the final HTML file"""

	with open(output_path, "w", encoding="utf-8") as output_file:
		output_file.write(content)

def	recover_settings() -> dict:
	"""Recover variables declared in settin.py"""
	data = {}

	for key, value in vars(settings).items():
		if not key.startswith("__"):
			data[key] = value
	return data

def render_template(template_content: str, data: dict) -> str:
	"""Replace template placeholders with settings values"""
	rendered_content = template_content

	for key, value in data.items():
		pattern = "{" + key + "}"
		rendered_content = rendered_content.replace(pattern, str(value))

	return rendered_content
	
def check_file(template_path: str) -> str:
	"""Check the extention and return the path if exist"""
	root, extension = os.path.splitext("templates/myCV.template")
	if extension != ".template":
		print("Error: Bad extentions")
		sys.exit()
	return root + ".html"


def	main():
	"""Entry point of my programm"""
	if (len(sys.argv) != 2):
		sys.exit()
	#Recover agrv[1] qui est le fichier .template a modifier
	template_path = sys.argv[1]
	#On check le fichier afin de voir si l'extensions est bonne
		#On se servira de ce path pour creer notre nouveau fichier.html
	output_path = check_file(template_path)

	#On parcours notre fichier template eton le copie dans une string avec la methode template_file.read
	with open(template_path, "r", encoding="utf-8") as template_file:
		template_content = template_file.read()

	#On va stocker dans un dict toutes les variables presentes dans notre fichier settings.py
	settings_data = recover_settings()

	#On creer une nouvelle str en remplacant les elements de settings present dans notre template
	rendered_content = render_template(
		template_content,
		settings_data
	)
	#Creation du nouvel html avec nouveau contenu dans outputh path
	create_html_model(output_path, rendered_content)
	

if __name__ == "__main__":
	main()