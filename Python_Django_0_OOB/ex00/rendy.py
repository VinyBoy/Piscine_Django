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
	if (len(sys.argv) != 2):
		sys.exit()

	template_path = sys.argv[1]
	output_path = check_file(template_path)

	with open(template_path, "r", encoding="utf-8") as template_file:
		template_content = template_file.read()

	settings_data = recover_settings()

	rendered_content = render_template(
		template_content,
		settings_data
	)



	create_html_model(output_path, rendered_content)
	

if __name__ == "__main__":
	main()