import pandas as pd
from sqlalchemy import create_engine, inspect
from django.http import HttpResponse
from django.shortcuts import render
from io import BytesIO


def index(request):
    if request.method == 'POST':
        db_url = request.POST.get('db_url')

        #  Reject website URLs early
        if db_url.startswith("http://") or db_url.startswith("https://"):
            return render(request, 'converter/index.html', {
                'error': 'Please enter a valid DATABASE connection URL, not a website link.'
            })

        try:
            # Create DB engine
            engine = create_engine(db_url)

            # Use inspector (works for ALL databases)
            inspector = inspect(engine)
            tables = inspector.get_table_names()

            if not tables:
                return render(request, 'converter/index.html', {
                    'error': 'No tables found in this database.'
                })

            # Prepare Excel in memory
            output = BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                for table in tables:
                    df = pd.read_sql_table(table, engine)
                    df.to_excel(writer, sheet_name=table[:31], index=False)

            output.seek(0)

            # Send file as response
            response = HttpResponse(
                output.getvalue(),
                content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
            )
            response['Content-Disposition'] = 'attachment; filename="database_export.xlsx"'
            return response

        except Exception as e:
            return render(request, 'converter/index.html', {
                'error': f'Connection failed: {str(e)}'
            })

    return render(request, 'converter/index.html')
