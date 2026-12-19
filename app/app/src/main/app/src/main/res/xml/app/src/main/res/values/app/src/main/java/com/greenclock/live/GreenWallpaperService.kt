package com.greenclock.live

import android.service.wallpaper.WallpaperService
import android.view.SurfaceHolder
import android.graphics.Canvas
import android.graphics.Paint
import android.graphics.Color
import android.graphics.Typeface
import android.os.Handler
import android.os.Looper
import android.os.Build
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.Calendar

class GreenWallpaperService : WallpaperService() {

    override fun onCreateEngine(): Engine {
        return GreenEngine()
    }

    inner class GreenEngine : Engine() {

        private val handler = Handler(Looper.getMainLooper())
        private var visible = false

        private val paint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            textAlign = Paint.Align.CENTER
            typeface = Typeface.create("sans-serif", Typeface.NORMAL)
        }

        private val drawTask = object : Runnable {
            override fun run() {
                drawClock()
                if (visible) handler.postDelayed(this, 1000)
            }
        }

        override fun onVisibilityChanged(isVisible: Boolean) {
            visible = isVisible
            handler.removeCallbacks(drawTask)
            if (visible) handler.post(drawTask)
        }

        override fun onSurfaceChanged(
            holder: SurfaceHolder,
            format: Int,
            width: Int,
            height: Int
        ) {
            super.onSurfaceChanged(holder, format, width, height)
            drawClock()
        }

        override fun onSurfaceDestroyed(holder: SurfaceHolder) {
            visible = false
            handler.removeCallbacks(drawTask)
            super.onSurfaceDestroyed(holder)
        }

        private fun persianDigits(value: String): String {
            val english = "0123456789"
            val persian = "۰۱۲۳۴۵۶۷۸۹"

            return value.map { ch ->
                val index = english.indexOf(ch)
                if (index >= 0) persian[index] else ch
            }.joinToString("")
        }

        private fun drawClock() {
            val holder = surfaceHolder
            var canvas: Canvas? = null

            try {
                canvas = holder.lockCanvas()

                if (canvas != null) {
                    val w = canvas.width.toFloat()
                    val h = canvas.height.toFloat()

                    canvas.drawColor(Color.rgb(6, 31, 23))

                    val now = Date()
                    val cal = Calendar.getInstance()
                    cal.time = now

                    val time = SimpleDateFormat(
                        "HH:mm:ss", Locale.US
                    ).format(now)

                    val weekdays = arrayOf(
                        "دوشنبه", "سه‌شنبه", "چهارشنبه",
                        "پنجشنبه", "جمعه", "شنبه", "یکشنبه"
                    )

                    val weekday = weekdays[
                        (cal.get(Calendar.DAY_OF_WEEK) + 5) % 7
                    ]

                    val solarDate: String
                    val lunarDate: String

                    if (Build.VERSION.SDK_INT >= 24) {
                        solarDate =
                            android.icu.text.SimpleDateFormat(
                                "yyyy/MM/dd",
                                android.icu.util.ULocale(
                                    "fa_IR@calendar=persian"
                                )
                            ).format(now)

                        lunarDate =
                            android.icu.text.SimpleDateFormat(
                                "yyyy/MM/dd",
                                android.icu.util.ULocale(
                                    "ar_SA@calendar=islamic-umalqura"
                                )
                            ).format(now)
                    } else {
                        solarDate = "نیازمند اندروید ۷ به بالا"
                        lunarDate = "نیازمند اندروید ۷ به بالا"
                    }

                    val p = paint

                    p.color = Color.rgb(255, 217, 115)
                    p.textSize = 27f * resources.displayMetrics.scaledDensity
                    canvas.drawText(weekday, w / 2, h * 0.30f, p)

                    p.color = Color.rgb(89, 255, 140)
                    p.textSize = 85f * resources.displayMetrics.scaledDensity
                    canvas.drawText(
                        persianDigits(time),
                        w / 2,
                        h * 0.45f,
                        p
                    )

                    p.color = Color.rgb(255, 217, 115)
                    p.textSize = 23f * resources.displayMetrics.scaledDensity
                    canvas.drawText(
                        "شمسی: ${persianDigits(solarDate)}",
                        w / 2,
                        h * 0.57f,
                        p
                    )

                    p.textSize = 21f * resources.displayMetrics.scaledDensity
                    canvas.drawText(
                        "قمری: ${persianDigits(lunarDate)}",
                        w / 2,
                        h * 0.65f,
                        p
                    )
                }
            } catch (_: Exception) {
            } finally {
                if (canvas != null) {
                    holder.unlockCanvasAndPost(canvas)
                }
            }
        }
    }
}
