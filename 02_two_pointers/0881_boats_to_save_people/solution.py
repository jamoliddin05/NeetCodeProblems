class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort()

        boats_count = 0
        lightest_ptr, heaviest_ptr = 0, len(people) - 1

        while lightest_ptr <= heaviest_ptr:
            if people[lightest_ptr] + people[heaviest_ptr] <= limit:
                lightest_ptr += 1
                heaviest_ptr -= 1
            else:
                heaviest_ptr -= 1

            boats_count += 1

        return boats_count


# Local only: running this file runs tests.py. Don't paste this part into the site.
if __name__ == "__main__":
    import tests

    raise SystemExit(tests.main())
