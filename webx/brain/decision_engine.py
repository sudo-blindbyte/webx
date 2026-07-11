from webx.models.attack_task import AttackTask


class DecisionEngine:

    def decide(self, memory):

        tasks = []

        technologies = memory.get("technologies", [])

        endpoints = memory.get("endpoints", [])

        # Example: Laravel detected
        for tech in technologies:

            if tech.name == "Laravel":

                tasks.append(
                    AttackTask(
                        module="Laravel Analyzer",
                        priority=95,
                        reason="Laravel fingerprint matched"
                    )
                )

        # Example: Admin panel discovered
        for endpoint in endpoints:

            if "/admin" in endpoint:

                tasks.append(
                    AttackTask(
                        module="Authorization",
                        priority=90,
                        reason="Admin endpoint discovered"
                    )
                )

        return sorted(
            tasks,
            key=lambda task: task.priority,
            reverse=True
        )