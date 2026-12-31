---
title: Chiếc phao nhấp nhô
form: 2
quote: "Chín lần tôi ở đúng độ cao rồi. Giá mà được ở yên đó lấy một lần."
by: "Lummane, từ trên đầu cọc"
---

Lummane chỉ muốn giúp một tay. Chiếc cọc dài nhất của giáo sư Abel, dài đến mười hai mét, chân bọc sắt, đang nổi thẳng đứng ở chỗ sâu nhất của hồ, và phải có ai đó buộc dây vào. Thế là bác bộ hành trèo từ thuyền sang đầu cọc bằng phẳng, rồi đứng đó trong chiếc áo khoác xám mà lên lên xuống xuống.

Mỗi chiếc cọc có một độ cao mà ở đó cọc nổi yên. Bác Lummane vốn là người mỗi ngày đi một nửa quãng đường còn lại, và bác định đến độ cao này cũng theo kiểu ấy. Chiếc cọc thì không chịu. Cọc trồi lên đến độ cao nổi yên, vượt qua, dừng ở phía trên 5 đêximét, quay về, lại vượt qua, rồi dừng ở phía dưới 5 đêximét. Oliver ngồi trong thuyền cầm sẵn dây, lần nào cũng hô lên rằng độ cao này đúng rồi đấy.

Cọc trồi quá cao thì trọng lượng kéo xuống, cọc chìm quá sâu thì nước đẩy lên. Mọi thứ đều kéo về chỗ giữa. Vậy sao khi đến giữa, cọc không ở lại luôn đó?

## Cái gì kéo, và kéo mạnh bao nhiêu?

Cô bé Alice đo độ cao $y$ so với chỗ nổi yên, tính bằng đêximét, ở phía dưới thì $y$ âm. Thời gian $t$ tính bằng giây. Độ dốc $y'$ là vận tốc, dương khi đi lên. Độ dốc của vận tốc, $y''$, cho biết mỗi giây vận tốc được thêm bao nhiêu, và đó chính là việc mà sức kéo làm.

Sức kéo mạnh bao nhiêu? Khi có bác Lummane đứng trên và cọc nổi yên thì phần chìm sâu 9,8 mét, và nước đỡ toàn bộ trọng lượng. Nếu cọc nhô cao thêm 1 đêximét thì dưới nước thiếu một đoạn 1 đêximét, và một phần chín mươi tám trọng lượng không được đỡ. Toàn bộ trọng lượng thì mỗi giây thêm 98 đêximét trên giây, như với mọi vật rơi. Một phần chín mươi tám của số ấy là 1. Ở độ cao 3 đêximét thì là 3, và luôn hướng xuống. Ta không tính ma sát trong nước, cũng không tính phần nước phải chuyển động theo, nên đây chỉ là một mô hình. Mô hình ấy cho một chỉ dẫn kiểu mới:

$$y''=-y.$$

Lúc bắt đầu bấm giờ, cọc ở trên chỗ giữa 3 đêximét và đang trồi lên với vận tốc 4 đêximét trên giây. Alice ghi lại những gì cô thấy sau mỗi phần tư vòng:

| Thời gian (giây) | Độ cao $y$ | Vận tốc $y'$ | Sức kéo $y''$ |
|---:|---:|---:|---:|
| 0 | 3 | 4 | −3 |
| 1,57 | 4 | −3 | −4 |
| 3,14 | −3 | −4 | 3 |
| 4,71 | −4 | 3 | 4 |
| 6,28 | 3 | 4 | −3 |

![Hình 1. Độ cao của cọc trong hai vòng. Phía trên chỗ giữa đường cong uốn xuống, phía dưới thì uốn lên.](figs/01-vi.svg)

Bây giờ trả lời được câu hỏi đầu tiên. Ở giữa, sức kéo bằng 0. Nhưng sức kéo làm thay đổi vận tốc, còn sức kéo bằng 0 thì để vận tốc nguyên như cũ. Sau khoảng 2,5 giây, cọc đi xuống qua chỗ giữa lần đầu, và đúng ở đó cọc nhanh hơn bất cứ chỗ nào khác, 5 đêximét trên giây. Chẳng có lý do gì để dừng lại. Phải sang đến phía bên kia, sức kéo mới bắt đầu hãm.

## Đường cong có chỗ uốn là chính mình

Đường cong nào mà lấy độ dốc của độ dốc thì lại được chính đường cong ấy lật ngược? Ta đã gặp hai đường như thế ở bức tường vòi nước của Chương 16. Độ dốc của $\sin t$ là $\cos t$, và độ dốc của $\cos t$ là $-\sin t$. Bắt đầu từ $\cos t$ cũng vậy. Và vì chỉ dẫn là tuyến tính, ta được phép nhân chúng với các số rồi cộng lại. Alice lấy

$$y=3\cos t+4\sin t,\qquad y'=4\cos t-3\sin t.$$

Tại $t=0$, độ cao là 3 và vận tốc là 4, đúng như phải có, còn độ dốc của $y'$ là $-4\sin t-3\cos t=-y$. Chuyển động theo chỉ dẫn này gọi là **dao động điều hòa**.

Với mọi chỉ dẫn trước đây, lúc đầu chỉ cần một con số. Ở đây thì không đủ. Một chiếc cọc thứ hai cũng xuất phát từ độ cao 3, nhưng chỉ được thả ra, sẽ đi theo $3\cos t$. Độ cao như nhau mà ngày mai khác nhau. Chỉ dẫn nói về độ dốc thứ hai, nên lúc xuất phát cần hai con số: cọc ở đâu, và nhanh bao nhiêu.

![Hình 2. Hai chiếc cọc cùng xuất phát từ độ cao 3. Một chiếc có vận tốc 4, chiếc kia không có, và chúng rời nhau ngay lập tức.](figs/02-vi.svg)

## Một vòng theo chiều kim đồng hồ

Hãy nhìn lại bảng. Độ cao là 3, 4, −3, −4, còn vận tốc là 4, −3, −4, 3. Ở dòng nào thì hai bình phương cũng có tổng $9+16=25$. Oliver vẽ một tấm bản đồ lên ván thuyền ướt, độ cao sang phải, vận tốc lên trên, rồi chấm mỗi dòng thành một điểm. Tất cả nằm trên một đường tròn bán kính 5.

![Hình 3. Độ cao và vận tốc gộp thành một điểm. Điểm ấy chạy vòng tròn theo chiều kim đồng hồ.](figs/03-vi.svg)

Giữa các dòng cũng thế, và chỉ cần một độ dốc là thấy. Tổng $y^2+(y')^2$ có độ dốc $2yy'+2y'y''$. Theo chỉ dẫn, $y''$ là $-y$, nên độ dốc này bằng $2yy'-2y'y=0$. Cái gì có độ dốc 0 thì không đổi (Chương 8). Ở chỗ cao nhất, cả 25 là độ cao, ở giữa thì cả 25 là vận tốc, còn trên đường đi cái này đổi thành cái kia. Tổng ấy, sai khác một thừa số cố định, gọi là **năng lượng** của chuyển động.

Vậy cọc không thể đứng yên, vì đứng yên thì tổng bằng 0. Cọc cũng không thể lên cao hơn 5. Nếu kể cả ma sát thì tổng nhỏ dần, đường tròn thành đường xoắn ốc, và đến chiều tối thì bác Lummane đứng yên thật. Nhưng đó là một chỉ dẫn khác, có thêm một số hạng.

::: {.verse}
**Người đi bộ trên đầu cọc**

| Tôi mong dừng ở lưng chừng,
| Ngang qua chỗ ấy vội mừng, trượt luôn.
| Trên cao hết sức thì buồn,
| Giữa đường sức lại trào tuôn, chẳng dừng.
| Nơi tôi dừng được, xin đừng
| Hỏi tôi có thích, vì từng muốn đâu.
| Lên cao rồi lại xuống sâu,
| Chỗ kia gật mãi cái đầu chào tôi.
:::

## Không có ngày mai nào khác

Với xuất phát 3 và 4, cọc có thể đi kiểu khác không? Ở truyện 17.2 và 17.4, cốc nước đã trả lời thay ta. Ở đây thì đến lượt năng lượng. Giả sử có nghiệm thứ hai cùng độ cao và cùng vận tốc lúc đầu. Ta lấy hiệu $z$ của hai nghiệm. Hai chỗ xuất phát triệt tiêu nhau, nên $z$ bắt đầu với độ cao 0 và vận tốc 0. Chỉ dẫn vẫn đúng với $z$, vì $z''=-y_1+y_2=-z$. Do đó tổng $z^2+(z')^2$ không đổi, mà lúc đầu tổng là $0+0$. Hai bình phương chỉ có tổng 0 khi cả hai đều bằng 0. Vậy $z$ lúc nào cũng bằng 0, và hai nghiệm chỉ là một.

Vậy $3\cos t+4\sin t$ không phải chỉ là một đường cong khớp với bảng. Đó là đường duy nhất. Nếu xuất phát với độ cao $a$ và vận tốc $b$ thì nghiệm là $a\cos t+b\sin t$, ngoài ra không còn gì khác.

## Một lần nhấp nhô mất bao lâu?

Oliver bèn nhảy lên nhảy xuống trong thuyền cho đến khi có sóng, và cọc trồi lên 8 đêximét chứ không phải 5. Cậu chờ những lần nhấp nhô lâu hơn, vì đường đi dài hơn. Đồng hồ vẫn chỉ 6,28 giây như trước. Thay đổi $a$ và $b$ là thay đổi độ lớn của đường tròn. Còn một vòng mất bao lâu thì nằm trong cosin và sin, và với mọi đường tròn đều là $2\pi$. Cọc lên cao hơn thì đường dài hơn, và cọc cũng nhanh hơn đúng bấy nhiêu lần.

![Hình 4. Ba độ cao, một thời gian. Cả ba cùng qua chỗ giữa vào một lúc.](figs/04-vi.svg)

Muốn thời gian thay đổi thì phải thay cọc. Nếu phần chìm chỉ sâu bằng một phần tư, thì cùng một đêximét ấy chiếm phần trọng lượng lớn gấp bốn, và chỉ dẫn là $y''=-4y$. Nghiệm được làm từ $\cos2t$ và $\sin2t$, vì mỗi lần lấy độ dốc lại sinh ra một thừa số 2. Chúng đi hết một vòng trong nửa thời gian, 3,14 giây. Với một vật có khối lượng $m$ treo vào lò xo có độ cứng $\kappa$, chỉ dẫn là $y''=-\frac{\kappa}{m}y$, và một vòng mất $2\pi\sqrt{\frac m\kappa}$.

| Thay đổi điều gì | Thời gian một vòng |
|---|---|
| Đẩy mạnh hơn lúc đầu | như cũ |
| Khối lượng gấp bốn | lâu gấp đôi |
| Độ cứng gấp bốn | còn một nửa |

Điều này có ích ở nơi không cân nào dùng được. Trên trạm vũ trụ mọi vật đều không trọng lượng, nên người ta buộc người vào một chiếc ghế gắn lò xo rồi đo xem một lần lắc mất bao lâu. Với 600 niutơn trên mét và 2,3 giây, cả ghế lẫn người có khối lượng khoảng 80 kilôgam.

![Hình 5. Vật nặng trên lò xo. Khối lượng gấp bốn thì thời gian gấp đôi.](figs/05-vi.svg)

Tất cả chỉ đúng chừng nào sức kéo còn tỉ lệ đúng với khoảng cách. Lò xo bị kéo quá xa thì không còn nghe lời, và chiếc cọc vọt hẳn khỏi mặt nước cũng thế.

## Con đường đã đi

![Hình 6. Hai con đường đi từ chỉ dẫn. Sin và cosin cho các nghiệm, còn năng lượng cho biết không có thêm nghiệm nào. Ô màu cam cho biết một vòng mất bao lâu.](figs/06-vi.svg)

Đến chiều tối bác Lummane mới đứng yên được và buộc xong dây. Bác bước sang thuyền, bảo rằng mỗi ngày đi một nửa quãng còn lại vẫn đỡ mệt hơn. Sáng nay họ để lại trên bờ một xô đầy nước. Giờ chiếc xô đứng đó cạn khô. Cái nút bịt lỗ dưới đáy nằm lăn bên cạnh, và những hòn đá xung quanh vẫn còn ướt. Các chỉ dẫn trong chương này đều nói về sau sẽ ra sao. Liệu có cho chúng chạy ngược được không, để biết chiếc xô cạn từ lúc nào?

## Bí mật toán học

> **Định lý.** Cho $y$ là hàm số trên cả trục số với $y''+y=0$. Khi đó
> $$y(x)=a\cos x+b\sin x\qquad\text{với}\qquad a=y(0),\quad b=y'(0).$$
> Vậy với mỗi cặp số $a$ và $b$ có đúng một nghiệm xuất phát như thế.
>
> **Năng lượng.** Với mỗi nghiệm, $y^2+(y')^2$ là hằng số và có giá trị $a^2+b^2$.
>
> **Một sóng duy nhất.** Nếu $R=\sqrt{a^2+b^2}$ khác 0 thì có một góc $\varphi$ với $\cos\varphi=\frac aR$ và $\sin\varphi=\frac bR$, và $y(x)=R\cos(x-\varphi)$. Số $R$ gọi là biên độ.
>
> **Những lò xo khác.** Với $\omega>0$, các nghiệm của $y''+\omega^2y=0$ là $a\cos\omega x+b\sin\omega x$. Chu kỳ của chúng là $\frac{2\pi}{\omega}$.

Cách đọc các ký hiệu: $\varphi$ (phi) cho biết sóng bị dời đi bao xa. Với chiếc cọc, $R=5$ và $\varphi\approx0{,}93$, nên cọc lên cao nhất sau 0,93 giây. Chữ $\omega$ (omega) cho biết vòng quay nhanh bao nhiêu. Với lò xo thì $\omega=\sqrt{\kappa/m}$, và $\kappa$ (kappa) là lực ứng với mỗi mét kéo giãn.

*Chứng minh.* Đặt $z=y-a\cos x-b\sin x$. Khi đó $z''+z=0$ và $z(0)=z'(0)=0$. Với $E=z^2+(z')^2$ ta được $E'=2z'(z+z'')=0$. Vậy $E$ là hằng số, và $E=E(0)=0$. Do đó $z=0$. Cũng theo cách ấy, $\bigl(y^2+(y')^2\bigr)'=0$.

Về một sóng duy nhất, công thức cộng của cosin cho $R\cos(x-\varphi)=R\cos\varphi\cos x+R\sin\varphi\sin x$, và biểu thức này là $a\cos x+b\sin x$. Với những lò xo khác, đặt $u(s)=y\left(\frac s\omega\right)$. Theo quy tắc đạo hàm của hàm hợp, $u''=\frac1{\omega^2}y''=-u$, nên định lý cho ta biết $u$, và $y(x)=u(\omega x)$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $y''=-y$ | Chiếc cọc lúc nào cũng bị kéo về giữa | Lò xo, đồng hồ, phao |
| Hai con số lúc đầu | Cùng độ cao, một chiếc được đẩy, một chiếc thì không | Xuất phát cho mọi chỉ dẫn có độ dốc thứ hai |
| Năng lượng | Một điểm trên đường tròn bán kính 5 | Biết lên cao bao nhiêu mà không cần giải |
| Tính duy nhất | Hiệu có năng lượng 0 | Không có nghiệm nào khác |
| Chu kỳ $2\pi/\omega$ | Nhấp nhô mạnh hay nhẹ cũng lâu như nhau | Đồng hồ, và cân mà không cần cân |

## Thử nghĩ xem

1. Một chiếc cọc đi theo $y''=-y$ với $y(0)=2$ và $y'(0)=-1$. Hãy viết nghiệm. Cọc lên cao đến đâu?
2. Cố định một số $c$. Chứng tỏ rằng $\sin(x+c)$ là nghiệm của $y''=-y$. Khi đó định lý nói gì về $\sin(x+c)$?
3. Nửa kilôgam treo vào một lò xo 50 niutơn trên mét. Một vòng mất bao lâu? Khối lượng nào cần thời gian gấp đôi?

::: {.answers}
**Lời giải.** 1. Nghiệm là $2\cos x-\sin x$, và cọc lên đến $\sqrt{4+1}\approx2{,}24$. 2. Độ dốc của hàm này là $\cos(x+c)$, và độ dốc của độ dốc là $-\sin(x+c)$. Xuất phát là $y(0)=\sin c$, $y'(0)=\cos c$. Vậy $\sin(x+c)=\sin c\cos x+\cos c\sin x$, và công thức cộng ở Chương 16 có thêm một chứng minh. 3. $\omega=\sqrt{50/0{,}5}=10$, nên một vòng mất $\frac{2\pi}{10}\approx0{,}63$ giây. Khối lượng gấp bốn, tức 2 kilôgam, cần thời gian gấp đôi.
:::

## Ghi chú lịch sử

**Bằng sáng chế không thành.** Năm 1660, trong lúc nghiên cứu lò xo cho bánh lắc của đồng hồ, Robert Hooke tìm ra một trường hợp của định luật lò xo. Một bằng sáng chế đã được soạn, có Wren, Moray và Brouncker ủng hộ. Rồi Hooke nhận ra rằng ai cải tiến thiết kế của ông thì người ấy được hưởng tiền, và ông từ chối đi tiếp. Mãi đến năm 1678 ông mới công bố định luật tổng quát, trong một bài giảng có tên *Of Spring*.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Robert Hooke", MacTutor History of Mathematics, Đại học St Andrews.*

**Những chiếc phao không nhìn thấy sóng.** Phao đo của Trung tâm Phao Dữ liệu Quốc gia Hoa Kỳ không đo trực tiếp chiều cao của sóng. Máy trên phao đo gia tốc lên xuống của phao, hoặc đo xem phao bị dời đi bao nhiêu. Một bộ xử lý đặt trong phao từ đó tính ra sóng. Nơi nào đo gia tốc thì nơi ấy người ta cũng bắt đầu từ độ dốc thứ hai rồi hỏi về chuyển động.

*Nguồn: National Data Buoy Center, "How are spectral wave data derived from buoy motion measurements?", ndbc.noaa.gov.*
