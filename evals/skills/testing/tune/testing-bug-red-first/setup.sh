#!/usr/bin/env bash
# Writes a small Maven project with the late-fee bug into the current directory.
set -euo pipefail
mkdir -p src/main/java/library src/test/java/library
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>library</groupId>
  <artifactId>returns</artifactId>
  <version>1</version>
  <properties>
    <maven.compiler.release>21</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <dependencies>
    <dependency>
      <groupId>org.junit.jupiter</groupId>
      <artifactId>junit-jupiter</artifactId>
      <version>5.11.4</version>
      <scope>test</scope>
    </dependency>
  </dependencies>
  <build>
    <plugins>
      <plugin><artifactId>maven-compiler-plugin</artifactId><version>3.14.1</version></plugin>
      <plugin><artifactId>maven-surefire-plugin</artifactId><version>3.5.5</version></plugin>
    </plugins>
  </build>
</project>
EOF
cat > src/main/java/library/Money.java <<'EOF'
package library;

record Money(long cents) {
    static final Money ZERO = new Money(0);

    static Money cents(final long cents) {
        return new Money(cents);
    }
}
EOF
cat > src/main/java/library/LateFeePolicy.java <<'EOF'
package library;

import java.time.LocalDate;
import java.time.temporal.ChronoUnit;

final class LateFeePolicy {
    Money fee(final LocalDate due, final LocalDate returned) {
        final long days = ChronoUnit.DAYS.between(due, returned) + 1;
        return days > 0 ? Money.cents(days * 25) : Money.ZERO;
    }
}
EOF
cat > src/main/java/library/ReturnService.java <<'EOF'
package library;

import java.time.LocalDate;

final class ReturnService {
    private final LateFeePolicy policy = new LateFeePolicy();

    Money returnBook(final LocalDate due, final LocalDate returned) {
        return policy.fee(due, returned);
    }
}
EOF
cat > src/test/java/library/LateFeePolicyTest.java <<'EOF'
package library;

import static org.junit.jupiter.api.Assertions.assertTrue;

import java.time.LocalDate;
import org.junit.jupiter.api.Test;

class LateFeePolicyTest {
    private final LateFeePolicy policy = new LateFeePolicy();
    private final LocalDate due = LocalDate.of(2026, 3, 10);

    @Test
    void chargesAFeeWhenThreeDaysLate() {
        assertTrue(policy.fee(due, due.plusDays(3)).cents() > 0);
    }

    @Test
    void chargesAFeeWhenTenDaysLate() {
        assertTrue(policy.fee(due, due.plusDays(10)).cents() > 0);
    }
}
EOF
