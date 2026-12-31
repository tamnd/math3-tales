---
title: Chân dung một đường cong
form: 2
quote: "Cái mũi thì đúng. Còn từ mũi ra đến hai tai là tôi đoán."
by: "Họa sĩ của đồn cảnh sát, nói về bức vẽ đầu tay"
---

Tòa án đang tìm một kẻ mà chưa ai thấy mặt. Trên cửa dán một tờ giấy, đề TRUY NÃ, dưới đó là $x^3-3x$, dưới nữa ghi: ai mang được chân dung đến thì thưởng một hũ mật ong. Oliver thay ba con số vào, chấm ba điểm lên giấy rồi đặt cái thước lên. Khít không chê vào đâu được. Năm phút sau cậu đã đứng trước bà thẩm phán, tay cầm một đường thẳng và một cái thìa.

Bà để cái thìa sang một bên. Giữa các điểm chấm thì đường cong đi thế nào, bà hỏi, và làm sao cậu biết được?

![Hình 1. Tờ truy nã, bức chân dung và cái thìa.](figs/01-vi.svg)

## Ba điểm chấm và bao nhiêu nghi phạm

Oliver đã chọn $-2$, $0$ và $2$. Công thức cho ra $-2$, $0$ và $2$. Thế thì kẻ bị truy nã là đường thẳng $y=x$, cậu nghĩ vậy. Bà thẩm phán bèn tự tay thay thêm $1$ và $-1$.

| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---:|---:|---:|---:|---:|
| $x^3-3x$ | $-2$ | $2$ | $0$ | $-2$ | $2$ |
| Đường thẳng của Oliver | $-2$ | $-1$ | $0$ | $1$ | $2$ |

Tại $1$, đường cong thấp hơn đường thẳng ba đơn vị. Vậy phải lấy năm điểm, hay một trăm điểm? Thêm điểm thì có đỡ, nhưng chưa xong chuyện, vì giữa điểm thứ chín và điểm thứ mười vẫn có thể có cả một quả núi. Các điểm chấm cho biết người ta đã thấy đường cong ở đâu. Còn ở giữa đường cong đi thế nào thì các điểm chấm không nói.

![Hình 2. Ba nghi phạm. Cả ba cùng đi qua ba điểm chấm ấy.](figs/02-vi.svg)

Về việc này ta có những nhân chứng tốt hơn. Đạo hàm $f'$ cho biết đường cong đi lên hay đi xuống. Đạo hàm cấp hai $f''$, tức độ dốc của độ dốc, cho biết đường cong uốn về phía nào. Mỗi nhân chứng lại nói được về cả một quãng dài cùng lúc. Vì thế không cần hỏi công thức hàng trăm câu. Chỉ cần **sáu câu hỏi**, ai có đủ câu trả lời thì vẽ được đường cong.

::: {.verse}
**Truy nã**

| Cầm ba cái điểm trong tay,
| Cậu đem thước kẻ thẳng ngay một hàng.
| Đường cong đâu có dễ dàng,
| Bên trên một quãng, rồi sang dưới liền.
| Xin thêm điểm nữa chỉ phiền,
| Hỏi xem dốc xuống hay lên chỗ nào,
| Hỏi xem uốn phía thấp, cao,
| Hai đầu đi mãi thì vào tận đâu.
:::

## Cuộc thẩm vấn

**Sống ở đâu?** Số nào cũng thay vào $f(x)=x^3-3x$ được. Vậy đường cong chạy suốt cả trục số, không hở chỗ nào. Đường cong này còn có một thói quen giúp ta đỡ được nửa việc: khi $x$ đổi dấu thì $f(x)$ cũng chỉ đổi dấu, $f(-2)=-f(2)$. Hàm số như vậy gọi là **hàm lẻ**. Xoay tờ giấy nửa vòng, hình vẽ trông vẫn y như cũ.

**Cắt trục ngang ở đâu?** Từ $x^3-3x=x(x^2-3)=0$ ta được $0$ và $\pm\sqrt3$, khoảng $\pm1{,}73$. Giữa hai nghiệm liền nhau, một đường cong liên tục không đổi bên được, vì muốn đổi thì dọc đường phải đi qua $0$ (đó là định lý giá trị trung gian). Nên mỗi quãng chỉ cần thử một số. Ta có $f(1)=-2$, vậy từ $0$ đến $\sqrt3$ đường cong nằm dưới trục.

**Lên ở đâu, xuống ở đâu?** Độ dốc là $f'(x)=3x^2-3=3(x-1)(x+1)$, bằng $0$ tại $-1$ và $1$. Tại $0$ độ dốc bằng $-3$, nên đường cong đi xuống trên cả quãng từ $-1$ đến $1$, còn ở ngoài quãng ấy thì đi lên. Tại $-1$ đường cong đang lên chuyển sang xuống, đó là một cực đại địa phương, cao $f(-1)=2$. Tại $1$ là một cực tiểu địa phương, $f(1)=-2$.

**Cong về phía nào?** Ở đây $f''(x)=6x$. Bên trái $0$ số này âm, nên độ dốc giảm dần và đường cong lõm, vồng lên như cây cầu. Bên phải $0$ đường cong lồi, võng xuống như sợi dây phơi. (Có sách gọi ngược lại. Ở đây đường cong lồi là đường nằm dưới dây cung của mình, như nửa bên phải của Hình 3.) Tại $0$ kiểu cong này chuyển sang kiểu cong kia. Chỗ như thế gọi là **điểm uốn**.

| | trước $-1$ | $-1$ | $-1$ đến $0$ | $0$ | $0$ đến $1$ | $1$ | sau $1$ |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $f'$ | $+$ | $0$ | $-$ | $-3$ | $-$ | $0$ | $+$ |
| $f''$ | $-$ | $-6$ | $-$ | $0$ | $+$ | $6$ | $+$ |
| $f$ | lên | $2$ | xuống | $0$ | xuống | $-2$ | lên |

**Ở hai đầu thì sao?** Tờ giấy có mép, còn đường cong thì đi tiếp. Vậy ta phải hỏi công thức. Ta viết $f(x)=x^3\big(1-\frac3{x^2}\big)$. Ra thật xa thì cái ngoặc gần bằng $1$, và đường cong đi lên đi xuống theo $x^3$. Bên phải đường cong vượt lên trên mọi mức, chẳng hạn $f(10)=970$, bên trái thì xuống dưới mọi mức. Vì thế cực đại địa phương $2$ không phải là giá trị lớn nhất. Mới đến $x=3$ đường cong đã ở độ cao $18$.

**Vậy mặt mũi ra sao?** Câu cuối này dành cho cây bút chì. Chấm các điểm trước: các nghiệm, chỗ cao, chỗ thấp và điểm uốn. Rồi nối lại, và trên mỗi quãng cái bảng cho biết nét bút phải đi lên hay đi xuống, cong về phía nào.

![Hình 3. Bức chân dung thứ nhất. Bên trái vồng lên, bên phải võng xuống, còn ở giữa đường cong cắt ngang tiếp tuyến của chính mình.](figs/03-vi.svg)

Oliver đem so với đường kẻ bằng thước. Ba điểm chấm thì đúng. Còn lại là cậu tự nghĩ ra.

## Một thoáng ngồi thẳng

Điểm uốn đáng được nhìn kỹ thêm. Hãy coi đường cong là con đường trên bản đồ, và bạn đạp xe trên đó từ trái sang phải. Chừng nào đường còn lõm, bạn nghiêng người sang phải. Khi đường lồi, bạn nghiêng sang trái. Ở giữa có một thoáng xe dựng thẳng.

Tại chỗ ấy đường cong cắt ngang tiếp tuyến. Trong bức chân dung của ta, tiếp tuyến tại $0$ là đường thẳng $y=-3x$, và hiệu giữa đường cong với đường thẳng ấy đúng bằng $x^3$. Bên trái hiệu này âm, bên phải dương. Đường cong từ phía dưới đi tới, chạm vào, rồi đi tiếp ở phía trên.

Từ đó Oliver rút ra một kết luận. Nếu xe dựng thẳng nghĩa là $f''=0$ thì chỉ việc tìm nghiệm của $f''$. Cậu thử với $x^4$. Đạo hàm cấp hai là $12x^2$, tại $0$ thì bằng $0$. Điểm uốn đây rồi, cậu nói. Nhưng ở cả hai bên $0$, số $12x^2$ đều dương. Người đi xe nghiêng trái, ngồi thẳng lên một thoáng, rồi lại nghiêng trái. Con đường chẳng hề đổi chiều cong.

Cho nên $f''(c)=0$ mới chỉ là một mối nghi. **Muốn có điểm uốn thì chiều cong ở hai bên phải khác nhau.** Với chỗ nằm ngang ta cũng từng phải dè chừng như vậy, vì nằm ngang chưa chắc đã là đỉnh.

![Hình 4. Ở cả hai đường cong, đạo hàm cấp hai tại điểm chấm bằng 0. Chỉ đường bên trái đổi chiều cong và cắt ngang tiếp tuyến.](figs/04-vi.svg)

::: {.verse}
**Trên xe đạp**

| Nghiêng phải, rồi nghiêng trái,
| Đường uốn khúc quanh co.
| Giữa hai lần nghiêng ấy
| Ngồi thẳng, khỏi phải lo.
|
| Nhưng nghiêng trái, ngồi thẳng,
| Rồi lại trái như thường,
| Thì chỉ là nghỉ chút,
| Chứ đâu đã đổi đường.
:::

## Tờ truy nã thứ hai

Hôm sau trên cửa có tờ giấy mới: $g(x)=\dfrac x{1+x^2}$. Lần này Oliver đã chuẩn bị kỹ. Theo cậu, đường cong nào rồi cuối cùng cũng bỏ đi thật xa, lên hoặc xuống, vì đường thứ nhất đã làm thế. Bà thẩm phán để cậu tự hỏi cả sáu câu.

Đường cong sống trên cả trục số, vì $1+x^2$ không bao giờ bằng $0$. Đây là hàm lẻ, chỉ cắt trục ngang tại $0$ và cùng dấu với $x$. Quy tắc đạo hàm của thương cho

$$g'(x)=\frac{1\cdot(1+x^2)-x\cdot2x}{(1+x^2)^2}=\frac{1-x^2}{(1+x^2)^2}.$$

Dùng quy tắc ấy lần nữa rồi rút gọn một thừa số $1+x^2$:

$$g''(x)=\frac{-2x\,(1+x^2)-(1-x^2)\cdot4x}{(1+x^2)^3}=\frac{2x\,(x^2-3)}{(1+x^2)^3}.$$

Hai mẫu đều dương, nên dấu chỉ do tử quyết định. Đường cong đi xuống cho đến $-1$, đi lên từ $-1$ đến $1$, rồi từ đó đi xuống. Giá trị nhỏ nhất là $g(-1)=-\frac12$, giá trị lớn nhất là $g(1)=\frac12$. Chiều cong đổi ba lần, tại $-\sqrt3$, $0$ và $\sqrt3$.

Còn hai đầu thì sao? Chia cả tử và mẫu cho $x$: $g(x)=\dfrac1{x+1/x}$. Ra xa thì mẫu rất lớn, nên $g(x)$ dần đến $0$, với $g(10)\approx0{,}099$ và $g(100)\approx0{,}01$. Đường cong này chẳng bỏ đi đâu cả. Ra xa, đường cong đến gần trục ngang bao nhiêu cũng được, và cứ ở gần như thế mãi. Đường thẳng mà đường cong cứ sát mãi vào như thế gọi là **đường tiệm cận**. (Ở đây đường cong chỉ gặp trục ngang tại $0$. Có những đường cong khác cắt đường tiệm cận của mình hết lần này đến lần khác.)

Số $\frac12$ có đúng là giá trị lớn nhất trên cả đường cong, hay chỉ lớn nhất quanh đó thôi? Trên cả đường cong, và ta chứng minh được ngay từ những gì vừa hỏi. Bên phải, đường cong lên cho đến $1$ rồi sau đó chỉ xuống. Bên trái, đường cong nằm dưới trục.

![Hình 5. Bức chân dung thứ hai. Đường cong không ra khỏi dải từ âm một nửa đến một nửa, và càng ra xa càng nép sát vào trục.](figs/05-vi.svg)

Oliver nghĩ ra một chỗ dùng cho khuôn mặt thứ hai. Giả sử $g(x)$ là lượng thuốc có trong máu $x$ giờ sau khi uống. (Thuốc thật có công thức riêng, nhưng các câu hỏi thì vẫn thế.) Khi đó đỉnh cho biết lúc nào trong máu có nhiều thuốc nhất, là sau một giờ. Điểm uốn cho biết lúc nào thuốc tan đi nhanh nhất, là sau $\sqrt3$ giờ, khoảng một giờ bốn mươi lăm phút. Từ lúc uống đến lúc ấy đường cong lõm, độ dốc giảm dần, sau đó đường cong lồi và độ dốc lại tăng. Vậy ở đó độ dốc nhỏ nhất, tức là xuống nhanh nhất.

## Đường cong có lỗ hổng

Vẽ xong hai bức, Oliver muốn bỏ qua câu hỏi đầu tiên. Bà thẩm phán bèn đưa cho cậu $\frac1x$. Tại $-1$ giá trị là $-1$, tại $1$ giá trị là $1$. Cậu nối hai điểm lại, và nét bút chạy qua $0$, nơi $\frac1x$ không có giá trị. Độ dốc là $-\frac1{x^2}$, luôn luôn âm. Vậy đường cong này đi xuống ở bên trái $0$ và đi xuống ở bên phải, thế mà tại $1$ lại cao hơn tại $-1$. Chẳng có gì mâu thuẫn. Hai mảnh không dính với nhau: đi từ trái sang, mảnh thứ nhất đến gần lỗ hổng thì tụt xuống dưới mọi mức, còn mảnh thứ hai thì từ cao vô tận đi xuống. Lỗ hổng cũng tính là một đầu, và ở đó ta cũng phải hỏi đường cong đi thế nào.

![Hình 6. Đường cong 1/x. Nét nối đứt đoạn là sai. Tại 0 hàm số không có giá trị.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Sáu câu hỏi theo đúng thứ tự.](figs/07-vi.svg)

Oliver được hũ mật ong, và được trả lại cái thìa. Bà thẩm phán treo các bức chân dung ngoài hành lang, dưới mỗi bức ghi một dòng. Bức thứ nhất: "Trốn thoát ở cả hai đầu." Bức thứ hai: "Vô hại. Chưa ai thấy ra khỏi dải từ âm một nửa đến một nửa." Dưới $\frac1x$ bà ghi: "Hai người."

Các bức chân dung đều vẽ tay, và ở gần điểm uốn cây bút chì cứ thế đi theo tiếp tuyến. Trên một đoạn ngắn chẳng ai thấy hai đường khác nhau. Oliver vừa liếm thìa vừa nghĩ. Tiếp tuyến chép lại đường cong tại một chỗ, chép được độ cao và độ dốc. Nếu bản chép có thêm cả cách cong của đường cong, rồi cả cách mà chỗ cong ấy thay đổi, thì từ một điểm duy nhất người ta giả mạo được đường cong đến tận đâu?

## Bí mật toán học

> **Điểm uốn.** Cho $f$ khả vi trên một khoảng mở chứa $c$. Điểm $c$ là điểm uốn của $f$ nếu có $\delta>0$ sao cho $f$ lồi trên một trong hai khoảng $(c-\delta;c]$, $[c;c+\delta)$ và lõm trên khoảng kia.
>
> **Cách tìm.** Nếu $f''$ liên tục và đổi dấu tại $c$ thì $c$ là điểm uốn và $f''(c)=0$. Riêng điều kiện $f''(c)=0$ thì chưa đủ, như $x^4$ cho thấy tại $0$.
>
> **Sáu câu hỏi.** 1. Tập xác định, và $f$ chẵn hay lẻ? 2. Nghiệm và dấu của $f$. 3. Nghiệm và dấu của $f'$: tăng, giảm, cực trị địa phương. 4. Dấu của $f''$: lồi, lõm, điểm uốn. 5. Giới hạn ở các đầu của tập xác định và ở các lỗ hổng. 6. Chấm các điểm rồi nối lại.

Hàm số là chẵn nếu $f(-x)=f(x)$, như $x^4$, và khi đó nửa bên trái là ảnh trong gương của nửa bên phải. Cực trị địa phương là tên chung cho cực đại và cực tiểu địa phương.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chỉ có điểm chấm thì chưa đủ | Ba nghi phạm qua ba điểm | Đừng vội tin cái thước |
| $f'$ và $f''$ nói về cả một quãng | Cái bảng dấu cộng, dấu trừ | Biết chuyện xảy ra giữa các điểm |
| Điểm uốn | Người đi xe ngồi thẳng rồi đổi bên | Tìm lúc thay đổi nhanh nhất hay chậm nhất |
| $f''=0$ mới là mối nghi | Trái, thẳng, lại trái | Xem cả hai bên |
| Hai đầu và lỗ hổng | "Hai người" | Không nối những gì rời nhau |

## Thử nghĩ xem

1. Hàm số $f(x)=x^4-4x^3$ đi lên ở đâu, đi xuống ở đâu? Giá trị nhỏ nhất là bao nhiêu?
2. Hàm số ấy có điểm uốn ở đâu?
3. Chỗ nằm ngang tại $0$ của hàm số ấy có phải là cực trị địa phương không?

::: {.answers}
**Lời giải.** 1. $f'(x)=4x^2(x-3)$. Đường cong đi xuống cho đến $3$, từ đó đi lên. Vậy giá trị nhỏ nhất là $f(3)=81-108=-27$. 2. $f''(x)=12x(x-2)$ dương khi $x<0$, âm giữa $0$ và $2$, dương khi $x>2$. Vậy chiều cong đổi tại $0$ và tại $2$. 3. Không. Trước $0$ đường cong đi xuống, sau $0$ vẫn đi xuống. Chỗ ấy nằm ngang, đồng thời là điểm uốn.
:::

## Ghi chú lịch sử

**Một chỗ không có tiếp tuyến.** Trong thư gửi Fermat ngày 22 tháng 11 năm 1636, Roberval viết về một đường cong cổ, đường conchoid. Đến một điểm nào đó đường ấy cong ra ngoài, từ đó trở đi lại cong vào trong, và ông cho điều ấy là đáng kinh ngạc. Ông nói thêm rằng tại điểm đó không kẻ được đường thẳng nào chạm vào đường cong, vì đường thẳng sát nhất lại cắt ngang. Trong một bài của Fermat in năm 1679, khi ông đã mất, những chỗ như thế được gọi là "puncta inflexionum", và ông bảo phải tìm ra chúng thì mới vẽ được đường cong cho hoàn chỉnh. Ngày nay đường thẳng cắt ngang ở đó cũng gọi là tiếp tuyến.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)", mục "Inflection point".*

**Tờ truy nã thứ hai có tên hẳn hoi.** Đường cong $y=\frac x{1+x^2}$ thuộc loại "serpentine", nghĩa là đường hình con rắn. De L'Hôpital và Huygens đã nghiên cứu loại đường này năm 1692, còn Newton đặt tên và nghiên cứu chúng năm 1701. Chúng có mặt trong bảng phân loại lớn của ông về các đường cong bậc ba, in ở London năm 1710. Nhìn phân số thì không thấy con rắn này là bậc ba. Phải nhân với mẫu đã: $x^2y+y=x$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Serpentine", MacTutor, Famous Curves.*
