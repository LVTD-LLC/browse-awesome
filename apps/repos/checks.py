from django.core.checks import Error, register

from apps.repos.editorial import iter_list_intro_validation_errors


@register()
def list_intro_content_check(app_configs, **kwargs):
    if app_configs is not None and not any(
        app_config.name == "apps.repos" for app_config in app_configs
    ):
        return []

    return [
        Error(
            str(error),
            hint="Fix the markdown frontmatter in apps/repos/list_intros before deploying.",
            id="repos.E001",
        )
        for error in iter_list_intro_validation_errors()
    ]
