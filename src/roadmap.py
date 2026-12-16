def build_roadmap(course: dict, profile: dict | None = None) -> list[str]:
    name = course.get("course_name", "chosen pathway")
    return [
        f"Confirm official eligibility and admission dates for {name}.",
        "Discuss the pathway with a parent, teacher, or qualified counselor.",
        "Compare at least three recognized institutions using official fee and accreditation details.",
        "Prepare required marksheets, ID, certificates, and other applicable documents.",
        "Apply through the official institution or admission portal.",
        "After admission, follow the curriculum and build practical skills.",
        "Review career options, projects, and internships each academic year."
    ]
