---
title: Đường cong có năm tay cầm
form: 2
quote: "Tôi chỉ kéo một tay cầm mà cả đường cong đi theo. Cái khăn trải bàn nhà tôi cũng có tật ấy."
by: "Giáo sư Abel, bên chiếc máy"
---

Chiếc máy dùng để cắt những ngọn đồi cho các trường học được gửi đến trong một thùng gỗ, và bác Vessolm phải cạy thùng bằng xà beng. Mặt trước máy có năm tay cầm, đặt tại các chỗ $0$, $\frac14$, $\frac12$, $\frac34$ và $1$ của một tấm ván dài một mét. Tay cầm nào cũng đẩy lên kéo xuống được, và phía sau có một sợi dây thép cho thấy đường cong sắp cắt.

Trên nắp máy ghi rõ máy làm được gì: *Chỉ đa thức.* Với năm tay cầm, đó là các đường cong $a+bx+cx^2+dx^3+ex^4$. Có thể cắm thêm tay cầm, và $n+1$ tay cầm cho các đa thức bậc không quá $n$.

Để thử máy, bác Vessolm chưa chọn đồi mà chọn một thung lũng có đáy nhọn. Độ cao tại chỗ $x$ là $|x-\frac12|$ mét. Cậu Oliver đẩy cả năm tay cầm vào đúng thung lũng. Sợi dây đi theo, nhưng không theo đến nơi.

| Vị trí $x$ | 0 | 0,25 | 0,5 | 0,75 | 1 |
|---|---:|---:|---:|---:|---:|
| Độ cao của tay cầm (m) | 0,5 | 0,25 | 0 | 0,25 | 0,5 |
| Độ cao của sợi dây (m) | 0,5 | 0,277 | 0,188 | 0,277 | 0,5 |

![Hình 1. Thung lũng, năm tay cầm đặt trên đó, và sợi dây. Chỉ ở hai mép sợi dây mới chạm tay cầm.](figs/01-vi.svg)

## Sợi dây buộc phải đi qua

"Dây trượt khỏi tay cầm rồi," Oliver nói. "Máy hỏng. Đường cong tốt phải đi qua mọi tay cầm, khi đó chỉ cần cắm cho đủ nhiều là xong."

Đường cong như thế có thật: qua năm điểm ở năm vị trí khác nhau có đúng một đa thức bậc không quá 4. Oliver tính ra, và thấy nó sát hơn sợi dây. Cậu tính tiếp cho 11 tay cầm, rồi 17 và 21.

| Số tay cầm trên thung lũng | Khe hở lớn nhất, đường đi qua mọi tay cầm (m) | Khe hở lớn nhất, sợi dây của máy (m) |
|---:|---:|---:|
| 5 | khoảng 0,074 | 0,188 |
| 11 | khoảng 0,33 | 0,123 |
| 17 | khoảng 5,6 | 0,098 |
| 21 | khoảng 48 | 0,088 |

Với 21 tay cầm, đường cong của cậu chạm thung lũng ở 21 chỗ, nhưng gần hai mép, giữa hai tay cầm, nó vọt lên cao bằng một tháp chuông. Sợi dây thì hầu như chẳng chạm vào đâu, thế mà lần nào cũng tốt hơn lần trước.

![Hình 2. Mười một tay cầm. Đường đi qua tất cả văng ra ở gần hai mép, sợi dây vẫn êm.](figs/02-vi.svg)

Các đa thức Taylor (Chương 9) cũng không giúp được. Chúng làm từ những độ dốc tại một chỗ, mà thung lũng thì không có độ dốc ở đáy. Ngọn đồi thứ hai của viện bảo tàng còn không có độ dốc ở đâu cả (Truyện 14.6).

## Các sợi chỉ làm việc gì

Sau mặt máy, cô bé Alice tìm thấy những sợi chỉ. Ta chọn một chỗ, chẳng hạn $x=\frac12$. Mỗi tay cầm được nối với tay cầm kế bên bằng một sợi chỉ, và ở chính giữa mỗi sợi có một hạt cườm. Giữa bốn hạt cườm lại có ba sợi chỉ mới, cũng có hạt cườm ở giữa. Cứ thế cho đến khi chỉ còn một hạt, và hạt này đỡ sợi dây thép.

![Hình 3. Các sợi chỉ tại chỗ một phần hai. Năm tay cầm, bốn hạt cườm, rồi ba, hai, một.](figs/03-vi.svg)

Viết ra số: $0{,}5;\ 0{,}25;\ 0;\ 0{,}25;\ 0{,}5$ thành $0{,}375;\ 0{,}125;\ 0{,}125;\ 0{,}375$, rồi thành $0{,}25;\ 0{,}125;\ 0{,}25$, rồi $0{,}1875;\ 0{,}1875$, cuối cùng là $0{,}1875$. Ở chỗ $x$ khác, hạt cườm không nằm chính giữa mà ở đúng phần $x$ của mỗi sợi chỉ. Với $x=0{,}3$, tính từ đầu trái, hạt đã đi được ba phần mười sợi.

Vậy độ cao của sợi dây là trung bình của độ cao các tay cầm, trong đó mỗi tay cầm có một trọng số. Mỗi hạt cườm lấy phần $1-x$ của độ cao đầu trái sợi chỉ và phần $x$ của độ cao đầu phải. Giờ hãy đi ngược các sợi chỉ. Một lữ khách xuất phát từ hạt cườm cuối cùng và đi về phía các tay cầm. Đến mỗi hạt, anh rẽ trái với xác suất $1-x$, rẽ phải với xác suất $x$, và sau 4 bước thì tới một tay cầm. Dọc một đường đi thì các xác suất nhân với nhau, các đường khác nhau thì cộng lại, y như các phần kia. Vậy trọng số của tay cầm chính là xác suất để anh tới đó. Muốn tới tay cầm giữa, anh phải rẽ phải 2 lần và rẽ trái 2 lần. Có 6 cách đi như thế, nên tại $x=0{,}3$ trọng số ấy là $6\cdot0{,}3^2\cdot0{,}7^2$, khoảng 0,26. Cả năm trọng số vào khoảng $0{,}24$, $0{,}41$, $0{,}26$, $0{,}08$ và $0{,}01$. Tổng của chúng bằng 1.

Đường cong làm theo cách này gọi là **đa thức Bernstein** của thung lũng, bậc không quá 4. Với $n+1$ tay cầm thì bậc không quá $n$.

## Vì sao sợi dây đến gần

Sau $n$ bước với xác suất $x$, lữ khách đã rẽ phải khoảng $nx$ lần. Vậy anh tới gần chỗ $x$, và càng nhiều bước thì càng trúng. Sợi dây chủ yếu nghe những tay cầm đứng gần.

![Hình 4. Trọng số của các tay cầm tại chỗ 0,3, khi có 5, 17 và 65 tay cầm. Tay cầm màu xanh cách đó chưa đến 0,1. Các cột thấp dần, vì nhiều tay cầm hơn cùng chia nhau tổng bằng 1.](figs/04-vi.svg)

Gần bao nhiêu thì đủ? Cho trước một khe hở, ta chia đôi nó. Rồi ta xếp các tay cầm thành hai nhóm, gần và xa.

*Các tay cầm gần.* Tấm ván có hai mép, và hai mép ấy thuộc về ván. Vì thế, với một ngọn đồi không có bước nhảy, có một độ rộng $d$ dùng chung cho cả tấm ván: hai chỗ bất kỳ cách nhau chưa đến $d$ thì độ cao chênh nhau chưa đến nửa khe hở. Chương 6 gọi đó là tính liên tục đều. Mọi tay cầm gần hơn $d$ do đó đứng gần đúng độ cao, và trung bình của chúng lệch chưa đến nửa khe hở.

*Các tay cầm xa.* Chúng có thể đứng sai độ cao khá nhiều, nhưng mỗi cái không sai quá hai lần độ cao lớn nhất của ngọn đồi, mà độ cao lớn nhất thì có thật (Chương 6). May là chúng nhẹ cân. Lấy khoảng cách từ $x$ đến tay cầm mà lữ khách tới rồi bình phương lên. Trung bình của các bình phương ấy là $\frac{x(1-x)}n$. Công thức này ở đây ta tạm tin, không chứng minh.

Thử với $n=100$ tại $x=\frac12$. Trung bình ấy là $\frac{0{,}25}{100}=0{,}0025$. Ta gọi tay cầm là xa nếu nó cách ít nhất $0{,}1$, tức là bình phương ít nhất $0{,}01$. Nếu tất cả tay cầm xa có tổng trọng số $W$ thì riêng chúng đã góp vào trung bình ít nhất $W\cdot0{,}01$. Mà cả trung bình chỉ có $0{,}0025$, nên $W$ nhiều nhất là $\frac14$. Với $n=1000$ thì nhiều nhất là $\frac1{40}$.

Nói chung, trung bình ấy không quá $\frac1{4n}$, vì $x(1-x)$ lớn nhất ở chính giữa, và ở đó bằng $\frac14$. Một tay cầm xa có bình phương khoảng cách ít nhất là $d^2$. Vậy tổng trọng số của mọi tay cầm xa nhiều nhất là

$$\frac1{4nd^2}.$$

Phần sai do nhóm xa nhiều nhất là trọng số ấy nhân với hai lần độ cao lớn nhất. Khi $n$ đủ lớn, phần này cũng nhỏ hơn nửa khe hở còn lại. Cả $d$ lẫn $\frac1{4nd^2}$ đều không dính đến $x$, nên cùng một $n$ dùng được cho mọi chỗ. Đó là ngày chung, và các sợi dây **hội tụ đều** về ngọn đồi.

Về ngọn đồi, ta chỉ dùng một điều: nó không có bước nhảy, trên một tấm ván kể cả hai mép. Vậy ngọn đồi nào như thế, kể cả ngọn đồi không trơn ở đâu, cũng có một đa thức sát nó bao nhiêu tùy ý, ở mọi chỗ cùng lúc. Đó là **định lý xấp xỉ Weierstrass**.

![Hình 5. Ngọn đồi không chỗ nào trơn và hai sợi dây của nó, với 17 và với 257 tay cầm.](figs/05-vi.svg)

## Cái giá phải trả, và mép tấm ván

Sợi dây đáng tin nhưng không nhanh. Với thung lũng, khe hở lớn nhất nằm ở đáy: 0,188 mét khi $n=4$, rồi 0,098 khi $n=16$, 0,050 khi $n=64$ và 0,025 khi $n=256$. Tăng số tay cầm lên bốn lần thì khe hở còn một nửa. Với ngọn đồi thì tệ hơn. Có 257 tay cầm mà sợi dây vẫn lệch khoảng 8 xentimét, trong khi viện bảo tàng đòi một milimét. Một milimét thì làm được, định lý bảo thế. Còn rẻ hay đắt thì định lý không nói: có tới 16 triệu tay cầm, ở giữa đồi sợi dây vẫn cao hơn quá một milimét.

Có những đa thức tiết kiệm hơn. Đường cong đi qua mọi điểm của Oliver sẽ tốt lên nếu các điểm được đặt dày dần về phía hai mép, theo đúng cách. Với thung lũng và 21 điểm, khe hở lớn nhất khi ấy là 1,5 xentimét chứ không phải 48 mét. Với ngọn đồi và 257 điểm, khe hở chưa đến 1 xentimét.

Điều kiện về hai mép là cần thiết. Lấy độ cao $\frac1x$ trên tấm ván từ 0 đến 1, không kể chỗ 0. Nó không có bước nhảy, nhưng gần 0 thì vượt qua mọi con số. Còn một đa thức thì trên cả tấm ván không vượt quá một độ cao nào đó. Vậy dù chọn đa thức nào, vẫn có chỗ khe hở giữa hai bên vượt quá một mét.

Sợi dây có cái tài là dễ dắt. Giáo sư Abel đến xem máy, kéo thử một tay cầm, và cả đường cong nhẹ nhàng đi theo. Nếu cho tay cầm đi cả sang ngang, chỉ vài cái đã làm nên một hình tròn trịa. Nhiều phần mềm vẽ làm việc như vậy, và nét chữ trên màn hình cũng được ghi lại như vậy, mỗi khúc ba hoặc bốn tay cầm. Điều này bạn cứ tạm tin, hoặc mở một phần mềm vẽ ra mà tìm các tay cầm.

![Hình 6. Một vòm cong của chữ, làm bằng bốn tay cầm. Các sợi chỉ được vẽ cho một chỗ.](figs/06-vi.svg)

::: {.verse}
**Sợi dây**

| Tay cầm gần nói oang oang,
| Tay cầm xa chỉ khẽ khàng góp thêm.
| Dây nghe hết, uốn thật mềm,
| Chẳng cần chạm đủ, vẫn êm, vẫn gần.
|
| Cắm thêm tay nữa, dần dần
| Chỗ nào cũng sát, chỉ cần đợi lâu.
:::

## Con đường đã đi

![Hình 7. Khe hở có hai phần. Nhóm gần cần ngọn đồi không có bước nhảy và tấm ván kể cả mép, nhóm xa cần nhiều bước.](figs/07-vi.svg)

Các trường nhận được những ngọn đồi cắt theo đường cong 257 điểm của Oliver, còn viện bảo tàng nhận được một lá thư nói thật. "Khe hở là một xentimét, chưa phải một milimét," bác Vessolm viết. "Đa thức cho một milimét của quý viện thì có. Nhưng nó cần nhiều tay cầm hơn máy của tôi cắm được."

Trong xưởng bây giờ treo bảy tấm ván. Oliver đi dọc bức tường và tuyên bố từ nay ai đưa ngọn đồi nào ra, cậu cũng nói được ngày chung. "Được," Alice đáp và cầm bút chì lên. "Mình chọn đồi, cậu nói ngày. Cậu có chắc là mình không tìm ra một chỗ đến muộn không?"

## Bí mật toán học

> **Định nghĩa.** Với hàm số $f$ trên $[0;1]$ và $n\ge1$, **đa thức Bernstein** là $B_nf(x)=\sum_{k=0}^nf\big(\tfrac kn\big)\binom nkx^k(1-x)^{n-k}$.
>
> **Định lý Weierstrass.** Nếu $f$ liên tục trên $[a;b]$ thì với mỗi $\varepsilon>0$ có một đa thức $p$ sao cho $|f(x)-p(x)|<\varepsilon$ với mọi $x\in[a;b]$. Trên $[0;1]$: $B_nf\to f$ đều.
>
> **Lý do.** Cho $|f|\le M$, và $\delta$ là số ứng với $\frac\varepsilon2$ trong tính liên tục đều của $f$. Khi đó với mọi $x\in[0;1]$
> $$|B_nf(x)-f(x)|\le\underbrace{\frac\varepsilon2}_{\text{gần}}+\underbrace{2M\cdot\frac1{4n\delta^2}}_{\text{xa}}.$$

$f\big(\frac kn\big)$ là độ cao của tay cầm thứ $k$, đếm từ 0. $\binom nk$ là số cách đi có đúng $k$ lần rẽ phải, còn $\binom nkx^k(1-x)^{n-k}$ là trọng số. Các trọng số không âm và có tổng bằng 1. Chữ Hy Lạp $\varepsilon$ là khe hở cho phép, $\delta$ là độ rộng $d$ trong truyện. Khi $n>\frac M{\varepsilon\delta^2}$ thì vế phải nhỏ hơn $\varepsilon$. Tấm ván từ $a$ đến $b$ thì trước hết kéo dãn hoặc ép lại cho dài đúng 1. Khi $n$ tăng, hệ số tự do vẫn là $f(0)$, nhưng các hệ số khác nói chung đều thay đổi. Vì thế các đa thức $B_nf$ nói chung không phải là các tổng riêng của cùng một chuỗi lũy thừa.

## Sổ tay của Alice

| Ý | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Đi qua mọi điểm chưa phải là ở gần | Đường cong cao bằng tháp chuông | Hỏi về những chỗ nằm giữa các điểm |
| Sợi chỉ và hạt cườm | Năm, bốn, ba, hai, một | Tính đa thức Bernstein chỉ bằng phép lấy trung bình |
| Trọng số | Lữ khách rẽ phải với xác suất $x$ | Biết tay cầm nào đáng kể |
| Gần và xa | Tay cầm xanh và tay cầm cam | Chia một khe hở làm hai nửa |
| Ván kể cả mép, không bước nhảy | $\frac1x$ leo mất hút ở mép | Biết khi nào định lý đúng |

## Thử nghĩ xem

1. Ba tay cầm đặt trên thung lũng $|x-\frac12|$, tại $0$, $\frac12$ và $1$. Dùng các sợi chỉ, tìm độ cao của sợi dây tại $x=\frac12$.
2. Mọi tay cầm đều ở cùng độ cao $c$. Sợi dây sẽ ra sao? Còn nếu các tay cầm nằm trên một đường thẳng?
3. Các sợi dây với $n=4;16;64;\ldots$ có độ dốc ở mọi chỗ, và hội tụ đều về thung lũng. Vì sao thung lũng lại không có độ dốc ở đáy, và điều này có mâu thuẫn với Truyện 14.3 không?

::: {.answers}
**Lời giải.** 1. $\frac12;0;\frac12$ thành $\frac14;\frac14$ rồi thành $\frac14$. Ở đó sợi dây cao $\frac14$ mét. 2. Mọi hạt cườm đều ở độ cao $c$, nên sợi dây nằm ngang ở độ cao $c$. Với đường thẳng, các hạt cườm cũng nằm trên đường ấy, và sợi dây chính là đường thẳng ấy. 3. Hội tụ đều truyền lại tính liên tục, và thung lũng liên tục. Hội tụ đều không truyền lại độ dốc (Truyện 14.4). Không có mâu thuẫn nào.
:::

## Ghi chú lịch sử

**Người già và người trẻ.** Karl Weierstrass công bố định lý xấp xỉ năm 1885, khi ông đã 70 tuổi. Chẳng bao lâu sau, nhiều người tìm được cách chứng minh của riêng mình. Một trong số đó là Henri Lebesgue, sinh viên 23 tuổi của trường École Normale Supérieure ở Paris. Năm 1898 ông viết điều đó thành bài báo đầu tay, và ông bắt đầu từ ngọn đồi đơn giản nhất có góc, là $|x|$. Cách chứng minh với lữ khách là của Sergei Bernstein, trong những năm 1912 và 1913. Ông đi đến đó từ lý thuyết xác suất.

**Đường cong cho vỏ xe.** Paul de Casteljau vào làm ở hãng Citroën ngày 1 tháng 4 năm 1958. Mùa đông năm ấy ông viết một báo cáo nội bộ về những đường cong được các điểm dắt đi, và tháng 3 năm 1959 báo cáo được đăng ký ở cơ quan sáng chế của Pháp. "Thay vì vẽ đường cong biểu diễn một phương trình, chúng tôi phải tìm phương trình xác định một hình dáng!" về sau ông viết. Citroën GS là mẫu xe đầu tiên có toàn bộ vỏ xe được mô tả bằng toán học.

*Nguồn: A. Pinkus, "Weierstrass and approximation theory" (2000); A. Müller viết về Paul de Casteljau, Computer Aided Geometric Design 113 (2024), 102366.*
