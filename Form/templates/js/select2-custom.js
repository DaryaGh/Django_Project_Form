$(document).ready(function() {
    $('.js-example-basic-multiple').select2();
    // تنظیمات عمومی Select2
    $('.select2').select2({
        theme: 'bootstrap-5',
        placeholder: function() {
            return $(this).data('placeholder') || 'Please select an option';
        },
        allowClear: true,
        width: '100%',
        dropdownParent: $('.form-container') // برای نمایش بهتر در modal
    });

    // تغییر استایل برای تطبیق با Bootstrap
    $('.select2-container--bootstrap-5 .select2-selection').css({
        'border': '1px solid #dee2e6',
        'border-radius': '0.375rem',
        'transition': 'border-color 0.15s ease-in-out, box-shadow 0.15s ease-in-out'
    });

    // وقتی فیلد focus می‌شود
    $('.select2').on('select2:open', function() {
        $('.select2-container--open .select2-selection').css({
            'border-color': '#86b7fe',
            'box-shadow': '0 0 0 0.25rem rgba(13, 110, 253, 0.25)'
        });
    });

    // وقتی فیلد blur می‌شود
    $('.select2').on('select2:close', function() {
        $('.select2-selection').css({
            'border-color': '#dee2e6',
            'box-shadow': 'none'
        });
    });

    // اگر فرم چند مرحله‌ای است، باید در هر مرحله Select2 را مجدداً فعال کنیم
    $(document).on('formLoaded', function() {
        $('.select2').select2({
            theme: 'bootstrap-5',
            placeholder: function() {
                return $(this).data('placeholder') || 'Please select an option';
            },
            allowClear: true,
            width: '100%'
        });
    });
});
