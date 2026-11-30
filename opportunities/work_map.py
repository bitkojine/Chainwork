import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import NullFormatter


# Scores are judgments, not probabilities: delivery /45, winning /30, collection /25.
items = [
    ('CSV cleanup / SQLite', 'USD', 10, 30, (43, 5, 16), 'marketplace', (8, -22), 'left'),
    ('Excel report automation', 'INR', 1500, 12500, (42, 9, 17), 'marketplace', (8, 18), 'left'),
    ('Author website', 'USD', 200, 200, (43, 9, 13), 'btc_possible', (9, 15), 'left'),
    ('Basic CRM app', 'EUR', 100, 100, (35, 5, 16), 'marketplace', (-8, 8), 'right'),
    ('Booking dashboard', 'INR', 12500, 37500, (31, 4, 16), 'marketplace', (0, -24), 'center'),
    ('Property document sorting', 'USD', 250, 750, (31, 4, 17), 'marketplace', (10, 14), 'left'),
    ('Zoho → Monday migration', 'GBP', 500, 500, (27, 8, 24), 'marketplace', (8, 18), 'left'),
    ('Warehouse inventory app', 'INR', 25000, 100000, (25, 4, 16), 'marketplace', (8, -17), 'left'),
    ('Amethyst Android translation', 'BTC', 0.001, 0.001, (16, 5, 10), 'btc_possible', (9, 15), 'left'),
    ('Primal web translation', 'BTC', 0.0005, 0.0005, (27, 1, 8), 'lightning', (8, 16), 'left'),
    ('Jumble combined feed', 'BTC', 0.0001, 0.0001, (30, 4, 5), 'unconfirmed', (8, -20), 'left'),
    ('Excel expense dashboard', 'USD', 250, 750, (43, 7, 18), 'marketplace', (8, 15), 'left'),
    ('React API integration', 'USD', 1500, 3000, (30, 5, 17), 'marketplace', (25, -83), 'right'),
    ('CRM reporting upgrade', 'SGD', 30, 250, (22, 3, 16), 'marketplace', (26, -44), 'left'),
    ('Email template + editable PDFs', 'USD', 150, 150, (39, 3, 12), 'btc_possible', (12, 30), 'left'),
    ('Python / SQL pipelines', 'USD', 500, 500, (32, 5, 16), 'marketplace', (-10, -53), 'right'),
    ('Inventory spreadsheet cleanup', 'INR', 12500, 37500, (44, 9, 18), 'marketplace', (9, 28), 'left'),
    ('Monthly finance summary', 'USD', 30, 250, (44, 5, 17), 'marketplace', (-20, 60), 'right'),
    ('n8n model workflow', 'INR', 12500, 37500, (38, 4, 17), 'marketplace', (195, 106), 'right'),
    ('Docker catalog manager', 'USD', 250, 750, (29, 2, 15), 'marketplace', (20, -78), 'left'),
    ('n8n commerce reporting', 'USD', 250, 750, (22, 2, 15), 'marketplace', (-16, -58), 'right'),
    ('Coffee shop website', 'USD', 1100, 1100, (37, 5, 17), 'marketplace', (-9, 20), 'right'),
    ('ASP.NET deployment to Azure', 'USD', 363, 363, (33, 6, 18), 'marketplace', (9, -31), 'left'),
    ('React booking fixes', 'USD', 100, 100, (34, 7, 16), 'marketplace', (-9, 17), 'right'),
    ('Live inventory dashboard', 'INR', 12500, 37500, (28, 6, 17), 'marketplace', (-12, -32), 'right'),
]

sources = {
    'CSV cleanup / SQLite': 'https://www.freelancer.com/projects/sqlite/simple-python-sqlite-etl-pipeline',
    'Excel report automation': 'https://www.freelancer.com/projects/github/automate-excel-reports-with-github',
    'Author website': 'https://www.cryptotask.org/en/tasks/simple-website/6996',
    'Basic CRM app': 'https://www.peopleperhour.com/freelance-jobs/technology-programming/website-development/web-based-client-database-basic-crm-mvp-4532007',
    'Booking dashboard': 'https://www.freelancer.com/projects/full-stack-development/booking-dashboard-full-stack-build',
    'Property document sorting': 'https://www.freelancer.com/projects/ai-automation/document-organization-automation',
    'Zoho → Monday migration': 'https://www.peopleperhour.com/freelance-jobs/technology-programming/erp-crm-development/zoho-crm-to-monday-com-crm-4532868',
    'Warehouse inventory app': 'https://www.freelancer.com/projects/web-development/multi-location-inventory-web-app',
    'Amethyst Android translation': 'https://github.com/vitorpamplona/amethyst/issues/548',
    'Primal web translation': 'https://github.com/PrimalHQ/primal-web-app/issues/133',
    'Jumble combined feed': 'https://github.com/CodyTseng/jumble/issues/106',
    'Excel expense dashboard': 'https://www.freelancer.com/projects/data-visualization/interactive-excel-expense-dashboard',
    'React API integration': 'https://www.freelancer.com/projects/api-integration/react-frontend-api-integration-40841974',
    'CRM reporting upgrade': 'https://www.freelancer.com/projects/data-analysis/crm-reporting-automation-upgrade',
    'Email template + editable PDFs': 'https://www.cryptotask.org/en/tasks/designer-needed-html-email-template-and-editable-pdf-documents/6149',
    'Python / SQL pipelines': 'https://www.peopleperhour.com/freelance-jobs/technology-programming/data-science-analysis/hiring-data-engineer-for-python-sql-and-etl-development-4529624',
    'Inventory spreadsheet cleanup': 'https://www.freelancer.com/projects/data-analysis/clean-inventory-spreadsheet',
    'Monthly finance summary': 'https://www.freelancer.com/projects/data-analysis/monthly-financial-summary-build',
    'n8n model workflow': 'https://www.freelancer.com/projects/ai-workflow-automation/workflow-setup',
    'Docker catalog manager': 'https://www.freelancer.com/projects/docker/build-dockerized-product-catalog-manager',
    'n8n commerce reporting': 'https://www.freelancer.com/projects/n8n/commerce-reporting-automation',
    'Coffee shop website': 'https://www.peopleperhour.com/freelance-jobs/technology-programming/website-development/website-redesign-and-development-for-an-independent-coffee-s-4532573',
    'ASP.NET deployment to Azure': 'https://www.peopleperhour.com/freelance-jobs/technology-programming/website-development/asp-net-github-deployment-to-azure-4531360',
    'React booking fixes': 'https://www.peopleperhour.com/freelance-jobs/technology-programming/website-development/frontend-bug-fixing-car-rental-platform-4530116',
    'Live inventory dashboard': 'https://www.freelancer.com/projects/google-sheets/live-multi-city-inventory-dashboard',
}

# Independent leads need evidence for every step through receipt of real payment.
verified_end_to_end: dict[str, str] = {}
assistance_required = {
    'Inventory spreadsheet cleanup': 'Account holder submits bid',
    'Coffee shop website': 'Account holder submits proposal',
    'ASP.NET deployment to Azure': 'Account holder submits proposal',
    'React booking fixes': 'Needs manual proposal + Safari access',
    'Live inventory dashboard': 'Account holder submits bid',
}


def main():
    folder = Path(__file__).resolve().parent
    rates = json.loads((folder / 'rates.json').read_text())['data']['rates']
    paper, ink, subtle = '#fffdf8', '#242a2a', '#555f62'
    colors = {'marketplace': '#355f91', 'btc_possible': '#a24b10',
              'lightning': '#884c95', 'unconfirmed': '#676c70'}
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'svg.fonttype': 'none',
                         'svg.hashsalt': 'chainwork-job-map'})
    fig = plt.figure(figsize=(14, 9), facecolor=paper)
    ax = fig.add_axes((.105, .205, .835, .57), facecolor=paper)
    ax.set_xscale('log')
    ax.set(xlim=(4, 3500), ylim=(0, 100))
    ax.add_patch(Rectangle((4, 50), 96, 50, facecolor='#f1f6f9', zorder=0))
    ax.add_patch(Rectangle((100, 50), 3400, 50, facecolor='#edf5e9', zorder=0))
    ax.add_patch(Rectangle((4, 0), 96, 50, facecolor='#f6f3eb', zorder=0))
    ax.add_patch(Rectangle((100, 0), 3400, 50, facecolor='#faf0e8', zorder=0))
    ax.set_xticks([5, 10, 25, 50, 100, 200, 500, 1000, 3000],
                  ['€5', '€10', '€25', '€50', '€100', '€200', '€500', '€1,000', '€3,000'])
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.set_yticks(range(0, 101, 25))
    ax.tick_params(color='#9a9b90', labelcolor=subtle, length=4)
    ax.grid(alpha=.26, color='#8b9493', linewidth=.6)
    for side in ax.spines.values():
        side.set_color('#babdb3')
    ax.axvline(100, color='#68736b', linewidth=1.3)
    ax.axhline(50, color='#68736b', linewidth=1.3)
    for x, y, ha, label in [(4.45, 95, 'left', 'SMALL JOBS'), (3150, 95, 'right', 'BEST FIT'),
                           (4.45, 4, 'left', 'LOW RETURN'), (3150, 4, 'right', 'BIGGER BETS')]:
        ax.text(x, y, label, ha=ha, va='center', fontsize=9, fontweight='bold', color=subtle)
    plotted_items = [
        item for item in items
        if item[0] in verified_end_to_end or item[0] in assistance_required
    ]
    if not plotted_items:
        ax.text(.5, .61, 'No verified end-to-end opportunities', transform=ax.transAxes,
                ha='center', va='center', fontsize=19, fontweight='bold', color=ink,
                bbox={'facecolor': paper, 'edgecolor': '#babdb3', 'pad': 10})
        ax.text(.5, .41, f'{len(items)} leads screened. See the research notes for their blockers.',
                transform=ax.transAxes, ha='center', va='center', fontsize=11, color=subtle,
                bbox={'facecolor': paper, 'edgecolor': 'none', 'pad': 5})
    for title, currency, low, high, parts, route, offset, align in plotted_items:
        rate = float(rates[currency]) if currency != 'EUR' else 1
        low, high = low / rate, high / rate
        amount = (low + high) / 2
        score = sum(parts)
        color = colors[route]
        if low != high:
            ax.errorbar(amount, score, xerr=[[amount-low], [high-amount]], color=color,
                        alpha=.42, linewidth=1.4, capsize=3, zorder=2)
        ax.scatter(amount, score, s=65 if route != 'marketplace' else 48,
                   c=color, edgecolors=paper, linewidth=1.5, zorder=3)
        pay = f'€{low:,.0f}–{high:,.0f}' if low != high else f'€{amount:,.0f}'
        if currency == 'BTC':
            pay = f'{items_sats(rate, amount):,} sats · ≈€{amount:,.2f}'
        handoff = assistance_required.get(title) if title not in verified_end_to_end else None
        text = f'{title}\n{pay}' + (f'\n{handoff}' if handoff else '')
        annotation = ax.annotate(
            text, (amount, score), xytext=offset, textcoords='offset points',
            ha=align, va='center', color=ink, fontsize=9.3, linespacing=1.22, zorder=4,
            arrowprops={'arrowstyle': '-', 'color': color, 'alpha': .45, 'lw': .7}
            if abs(offset[1]) >= 30 else None,
        )
        annotation.set_url(sources[title])

    ax.set_xlabel('Advertised pay in euros  →   (log scale; bars show budget ranges)', color=ink, labelpad=12)
    ax.set_ylabel('Confidence I can win it, deliver, and collect  →', color=ink, labelpad=11)
    fig.text(.105, .947, 'The Chainwork job map', fontsize=33, fontweight='bold', color=ink)
    fig.text(.106, .895, 'How much does it pay?  Can I win, deliver, and collect?',
             color=subtle, fontsize=14)
    fig.text(.106, .835, '30 NOV 2026   •   INDEPENDENT AND ASSISTED LEADS',
             color=subtle, fontsize=9.1, fontweight='bold')
    for x, route, label in [(0.105, 'marketplace', 'Fiat marketplace'), (.304, 'btc_possible', 'Bitcoin possible'),
                            (.505, 'lightning', 'Lightning withdrawal'), (.728, 'unconfirmed', 'Payout unconfirmed')]:
        fig.text(x, .122, '●', color=colors[route], fontsize=12)
        fig.text(x+.018, .122, label, color=ink, fontsize=10)
    fig.text(.105, .070, 'Assisted leads label the handoff. Their confidence score assumes that step is resolved.',
             color=subtle, fontsize=9)
    fig.text(.105, .043, f'Coinbase reference: €{1/float(rates["BTC"]):,.2f}/BTC. Testnet rewards, closed jobs and hourly jobs without a total are off the chart.',
             color=subtle, fontsize=9)
    fig.savefig(folder / 'chainwork-job-map.png', dpi=160, facecolor=paper)
    svg = folder / 'chainwork-job-map.svg'
    fig.savefig(svg, facecolor=paper, metadata={'Date': None})
    svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines()) + '\n')


def items_sats(euros_to_btc, euros):
    return round(euros_to_btc * euros * 100_000_000)


if __name__ == '__main__':
    main()
