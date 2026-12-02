import math


def validate_positive_input(value: float, name: str) -> None:
    """
    التحقق من أن القيمة المدخلة رقم موجب أكبر من الصفر.
    تطلق خطأ ValueError إذا كانت القيمة سالبة أو صفراً.
    """
    if value <= 0:
        raise ValueError(f"خطأ: يجب أن تكون قيمة ({name}) أكبر من الصفر. القيمة المدخلة: {value}")


def validate_non_negative_input(value: float, name: str) -> None:
    """
    التحقق من أن القيمة المدخلة رقم غير سالب (أكبر من أو يساوي الصفر).
    """
    if value < 0:
        raise ValueError(f"خطأ: لا يمكن أن تكون قيمة ({name}) سالبة. القيمة المدخلة: {value}")


def calculate_eoq(annual_demand: float, ordering_cost: float, holding_cost: float) -> float:
    """
    حساب كمية الطلب الاقتصادية (EOQ) باستخدام معادلة ويلسون:
    EOQ = sqrt((2 * D * S) / H)
    """
    validate_positive_input(annual_demand, "الطلب السنوي (D)")
    validate_positive_input(ordering_cost, "تكلفة الطلب الواحد (S)")
    validate_positive_input(holding_cost, "تكلفة التخزين السنوية للوحدة (H)")

    return math.sqrt((2 * annual_demand * ordering_cost) / holding_cost)


def calculate_reorder_point(annual_demand: float, lead_time_days: float, working_days_per_year: int = 250) -> float:
    """
    حساب نقطة إعادة الطلب (Reorder Point - ROP):
    ROP = (الطلب السنوي / أيام العمل السنوية) * فترة التوريد بالأيام
    """
    validate_positive_input(annual_demand, "الطلب السنوي (D)")
    validate_non_negative_input(lead_time_days, "فترة التوريد بالأيام (L)")
    validate_positive_input(working_days_per_year, "أيام العمل في السنة")

    daily_demand = annual_demand / working_days_per_year
    return daily_demand * lead_time_days


def calculate_total_inventory_cost(
    annual_demand: float,
    ordering_cost: float,
    holding_cost: float,
    order_quantity: float
) -> dict:
    """
    حساب تكاليف المخزون السنوية التفصيلية بناءً على كمية الطلب:
    - عدد الطلبات السنوية
    - تكلفة الطلب السنوية
    - تكلفة التخزين السنوية
    - التكلفة الإجمالية للمخزون
    """
    validate_positive_input(order_quantity, "كمية الطلب (Q)")

    orders_per_year = annual_demand / order_quantity
    annual_ordering_cost = orders_per_year * ordering_cost
    annual_holding_cost = (order_quantity / 2) * holding_cost
    total_cost = annual_ordering_cost + annual_holding_cost

    return {
        "orders_per_year": round(orders_per_year, 2),
        "annual_ordering_cost": round(annual_ordering_cost, 2),
        "annual_holding_cost": round(annual_holding_cost, 2),
        "total_cost": round(total_cost, 2)
    }


def analyze_inventory_system(
    annual_demand: float,
    ordering_cost: float,
    holding_cost: float,
    lead_time_days: float,
    working_days_per_year: int = 250
) -> None:
    """
    دالة رئيسية لتشغيل التحليل الكامل وطباعة النتائج مع الوحدات الهندسية.
    """
    try:
        eoq = calculate_eoq(annual_demand, ordering_cost, holding_cost)
        rop = calculate_reorder_point(annual_demand, lead_time_days, working_days_per_year)
        costs = calculate_total_inventory_cost(annual_demand, ordering_cost, holding_cost, eoq)

        print("-" * 55)
        print("نتائج تحليل نظام إدارة المخزون (EOQ Model)")
        print("-" * 55)
        print(f"المدخلات: D={annual_demand} وحدة/سنة | S={ordering_cost} ريال/طلب | H={holding_cost} ريال/وحدة/سنة | L={lead_time_days} يوم")
        print(f"1. كمية الطلب الاقتصادية (EOQ)      : {eoq:.2f} وحدة")
        print(f"2. نقطة إعادة الطلب (ROP)           : {rop:.2f} وحدة")
        print(f"3. عدد الطلبات المتوقع في السنة     : {costs['orders_per_year']} طلب/سنة")
        print(f"4. تكلفة الطلب السنوية              : {costs['annual_ordering_cost']} ريال")
        print(f"5. تكلفة التخزين السنوية            : {costs['annual_holding_cost']} ريال")
        print(f"6. التكلفة الإجمالية لإدارة المخزون : {costs['total_cost']} ريال/سنة")
        print("-" * 55)

    except ValueError as e:
        print(f"\n[تنبيه مدخلات خاطئة] {e}\n")


if __name__ == "__main__":
    # مثال 1: مصنع قطع غيار سيارات (حالة قياسية)
    print("\n>>> تشغيل المثال 1 (حالة قياسية):")
    analyze_inventory_system(
        annual_demand=10000,
        ordering_cost=50,
        holding_cost=2.5,
        lead_time_days=5,
        working_days_per_year=250
    )

    # مثال 2: مستودع أجهزة إلكترونية (تكلفة تخزين عالية)
    print("\n>>> تشغيل المثال 2 (تكلفة تخزين مرتفعة):")
    analyze_inventory_system(
        annual_demand=2400,
        ordering_cost=120,
        holding_cost=15,
        lead_time_days=10,
        working_days_per_year=300
    )

    # مثال 3: اختبار التعامل مع المدخلات الخاطئة (قيمة سالبة / صفر)
    print("\n>>> تشغيل المثال 3 (اختبار معالجة الأخطاء):")
    analyze_inventory_system(
        annual_demand=-500,
        ordering_cost=50,
        holding_cost=2.5,
        lead_time_days=5
    )