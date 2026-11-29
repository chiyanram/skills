#!/usr/bin/env bash
# Writes a small Maven project with the free-shipping bug into the current directory.
set -euo pipefail
mkdir -p src/main/java/shop src/test/java/shop
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>shop</groupId>
  <artifactId>checkout</artifactId>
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
cat > src/main/java/shop/Shipping.java <<'EOF'
package shop;

enum Shipping { FREE, STANDARD }
EOF
cat > src/main/java/shop/Cart.java <<'EOF'
package shop;

record Cart(long subtotalCents) {
}
EOF
cat > src/main/java/shop/FreeShippingRule.java <<'EOF'
package shop;

import java.math.BigDecimal;

final class FreeShippingRule {
    boolean applies(final BigDecimal subtotalEur) {
        return subtotalEur.compareTo(new BigDecimal("100")) >= 0;
    }
}
EOF
cat > src/main/java/shop/CheckoutService.java <<'EOF'
package shop;

import java.math.BigDecimal;

final class CheckoutService {
    private final FreeShippingRule rule;

    CheckoutService(final FreeShippingRule rule) {
        this.rule = rule;
    }

    Shipping shippingFor(final Cart cart) {
        final BigDecimal subtotal = BigDecimal.valueOf(cart.subtotalCents()).movePointLeft(3);
        return rule.applies(subtotal) ? Shipping.FREE : Shipping.STANDARD;
    }
}
EOF
