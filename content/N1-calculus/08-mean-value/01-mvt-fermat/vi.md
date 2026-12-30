---
title: Trên đỉnh thì phẳng
form: 2
quote: "Leo cả buổi sáng. Đến chỗ hết dốc thì tôi ngồi xuống."
by: "Trích sổ lưu niệm của một ngọn đồi nhỏ"
---

Oliver có bốn cái bánh mì kẹp mà không có gì để đựng. Cậu chỉ có một tấm sắt tây vuông, mỗi cạnh mười hai xentimét, ngày trước là đáy một hộp bánh quy. Cắt ở bốn góc bốn ô vuông nhỏ bằng nhau rồi bẻ bốn cạnh lên thì được một cái hộp không nắp. Ô vuông nhỏ thì hộp rộng mà thấp, ô vuông lớn thì hộp hẹp mà cao. Sắt tây chỉ cắt được một lần, nên cậu muốn biết trước hộp nào đựng được nhiều nhất. Trong lúc nghĩ, cậu ăn mất ba cái bánh, cho bài toán nhỏ bớt đi.

Làm sao tìm được cỡ tốt nhất mà không phải thử hết mọi cỡ?

## Một tấm sắt, nhiều cái hộp

Gọi cạnh của ô vuông nhỏ là $x$, tính bằng xentimét. Bẻ lên thì thành hộp cao $x$. Đáy hộp mất đi một đoạn $x$ ở mỗi đầu, nên là hình vuông cạnh $12-2x$. Vậy hộp đựng được

$$V(x)=x\,(12-2x)^2$$

xentimét khối, còn $x$ có thể là một số bất kỳ từ $0$ đến $6$. Ở $0$ thì chưa bẻ gì lên cả, ở $6$ thì đáy chẳng còn gì. Hai cái hộp ấy không đựng nổi cái bánh nào.

![Hình 1. Tấm sắt tây với bốn ô vuông nhỏ ở góc, và cái hộp làm ra từ tấm sắt ấy.](figs/01-vi.svg)

| $x$ (cm) | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cạnh đáy | 12 | 10 | 8 | 6 | 4 | 2 | 0 |
| Đựng được (cm³) | 0 | 100 | **128** | 108 | 64 | 20 | 0 |

Oliver đã đặt cược vào hình lập phương, vì hình ấy dài, rộng, cao đều bằng nhau, trông rất công bằng. Trong bảng, hình lập phương nằm ở $x=4$. Hộp ấy đựng được $64$, đúng một nửa so với hộp có $x=2$.

![Hình 2. Hình lập phương của Oliver và hộp có x = 2, cắt từ hai tấm sắt bằng nhau. Hộp thấp đựng được gấp đôi.](figs/02-vi.svg)

Trong các số nguyên thì $2$ thắng. Nhưng sắt tây đâu cần số nguyên. Cỡ tốt nhất có thể là $1{,}9$ hay $2{,}07$, mà từ $0$ đến $6$ có vô số cỡ, Oliver thử cả đời cũng không hết.

## Nhích sang phải một chút

Alice vẽ tất cả các hộp cùng một lúc thành một đường cong. Cỡ $x$ chạy sang phải, thể tích chạy lên trên. Rồi cô bé hỏi từng cỡ cùng một câu: nếu ô vuông to thêm một chút thì sao?

Ở $x=1$ đường cong đi lên, tức là to thêm một chút thì tốt hơn, vậy $1$ chưa phải cỡ tốt nhất. Ở $x=3$ đường cong đi xuống. Ở đó nhỏ bớt một chút lại tốt hơn, nên $3$ cũng không phải. Đường cong lên hay xuống nhanh đến đâu thì đo bằng **độ dốc**. Độ dốc của đường cong tại một điểm là hệ số góc của tiếp tuyến ở đó, tức là đường thẳng tiếp xúc với đường cong. (Trong chương này ta nói "độ dốc" cho đường cong và "hệ số góc" cho đường thẳng.) Con số ấy cũng chính là đạo hàm $V'(x)$: số mà $\frac{V(x+h)-V(x)}h$ dần đến khi bước $h$ nhỏ dần. Nhân ra thì $V(x)=4x^3-48x^2+144x$. Theo Chương 7, đạo hàm của $x^3$ là $3x^2$, của $x^2$ là $2x$, của $x$ là $1$. Vậy

$$V'(x)=12x^2-96x+144=12\,(x-2)(x-6).$$

Ở $1$ đạo hàm bằng $60$, ở $3$ bằng $-36$. Ở hai đầu, $0$ và $6$, hộp chẳng đựng được gì, nên cỡ tốt nhất nằm ở giữa. Tại đó đường cong không thể đang lên mà cũng không thể đang xuống. Vậy độ dốc bằng $0$, và điều này chỉ xảy ra ở $2$ và ở $6$.

![Hình 3. Thể tích của tất cả các hộp. Ở 1 đường cong đi lên, ở 3 đi xuống, còn ở 2 đường thẳng tiếp xúc với đường cong nằm ngang.](figs/03-vi.svg)

Số $6$ đã bị loại rồi. Thế là chỉ còn $2$, và việc tìm kiếm đến đây là xong. Nhưng có chắc rằng ở chỗ cao nhất đường cong phải nằm ngang không? Biết đâu trên đỉnh lại hơi nghiêng một tí? Alice đứng ở $x=2$ rồi bước thử về cả hai phía.

| Bước $h$ tính từ $x=2$ | −1 | −0,1 | −0,01 | 0,01 | 0,1 | 1 |
|---|---:|---:|---:|---:|---:|---:|
| Thể tích thay đổi | −28 | −0,244 | −0,002404 | −0,002396 | −0,236 | −20 |
| Lấy số ấy chia cho $h$ | 28 | 2,44 | 0,2404 | −0,2396 | −2,36 | −20 |

Về phía nào thì thể tích cũng giảm, vì từ trên đỉnh bước đi đâu cũng là xuống. Nhưng ở bên phải ta chia cho một bước dương, còn ở bên trái chia cho một bước âm. Vậy các số chia được ở bên phải đều dưới $0$, còn ở bên trái đều trên $0$. Hãy đọc hàng cuối từ hai đầu vào giữa. Từ bên trái hay từ bên phải, các số ấy đều dần đến độ dốc tại chính điểm $2$, mà tại đó chỉ có một con số thôi.

Lý do ấy đúng cho mọi đường cong. Bây giờ gọi độ cao của đường cong tại $x$ là $f(x)$. Gọi $c$ là vị trí của một cái đỉnh, và giả sử đường cong còn đi tiếp một đoạn về cả hai phía. Gần $c$ không có chỗ nào cao hơn $f(c)$, nên với những bước nhỏ, hiệu $f(c+h)-f(c)\le0$, tức là lớn nhất cũng chỉ bằng $0$. Khi $h>0$, chia hiệu ấy cho $h$ ta được một số $\le0$. Các số đều $\le0$ thì giới hạn của chúng cũng $\le0$, vậy $f'(c)\le0$. Khi $h<0$, chia hiệu ấy cho $h$ ta được một số $\ge0$, vậy $f'(c)\ge0$. Chỉ có một số thỏa mãn cả hai, đó là $0$. Đây là **định lý Fermat**: tại một cái đỉnh không nằm ở đầu mút, đường cong mà có độ dốc thì độ dốc ấy bằng $0$. Tại chỗ thấp nhất cũng thế, chỉ là hai dấu đổi chỗ cho nhau.

::: {.verse}
**Trên đỉnh**

| Bước sang bên phải: xuống rồi,
| Quay sang bên trái: than ôi, xuống liền.
| Đường mà còn dốc ngược lên
| Thì nhìn sang phải thấy nền đất cao.
| Đường mà dốc xuống thì sao?
| Thì nhìn sang trái, đồi cao rành rành.
| Mà đây hai phía xung quanh
| Toàn là thấp cả, nên đành phẳng thôi.
:::

## Cái gò và bậc cửa

Oliver bẻ hộp, đặt cái bánh cuối cùng vào. Cậu muốn ăn ở chỗ cao nhất của con đường trong vườn. Con đường bắt đầu ở bờ sông, kết thúc ở cửa nhà, dài ba mươi mét. Nếu $x$ đếm theo từng mười mét thì độ cao so với mặt sông là $f(x)=x^3-\frac92x^2+6x$ mét.

Đi được mười mét thì Oliver đứng trên một cái gò. Phía trước dốc xuống, phía sau cũng dốc xuống. Cậu ngồi xuống, mở hộp, tuyên bố đây là đỉnh. Bỗng có gì đen đen động đậy ở phía trên. Mèo Euclid đang ngồi trên bậc cửa, cao hơn cậu hai mét.

![Hình 4. Con đường trong vườn. Cái gò là đỉnh so với những chỗ ngay cạnh, nhưng bậc cửa còn cao hơn.](figs/04-vi.svg)

Dù thế, cái gò vẫn có tên riêng. Điểm $c$ là một **cực đại địa phương** nếu có một khoảng cách $\delta>0$ (chữ d trong tiếng Hy Lạp, đọc là "đen-ta") sao cho mọi chỗ cách $c$ chưa tới $\delta$ đều không cao hơn chỗ $c$. Trên cái gò thì $\delta=1$ là được, tức là mười mét về mỗi phía. Tương tự, chỗ trũng ở $x=2$ là một **cực tiểu địa phương**. Định lý Fermat chỉ cần có vậy, vì chỉ xét những bước nhỏ. Cũng vì thế mà định lý không phân biệt được cái gò với chỗ cao nhất của cả con đường.

Còn bậc cửa thì sao? Độ dốc ở đó là $f'(3)=6$, chẳng phẳng chút nào. Định lý vẫn không sai. Ở cuối đường ta chỉ bước được về bên trái, nên trong hai bất đẳng thức lúc nãy thiếu mất một.

Vậy Oliver cần một bản danh sách. Một con đường liền một mạch, không có chỗ nhảy và có đủ hai đầu, thì ở đâu đó phải có chỗ cao nhất. Đó là định lý giá trị lớn nhất và nhỏ nhất của Chương 6. Chỗ ấy hoặc là một đầu đường, hoặc nằm giữa hai đầu. Nếu nằm giữa và con đường có độ dốc ở đó thì độ dốc bằng $0$. Một điểm nằm bên trong mà có đạo hàm bằng $0$ gọi là **điểm dừng**. Ở đây $f'(x)=3(x-1)(x-2)$, nên có hai điểm dừng, và danh sách rất ngắn.

| Chỗ | $x=0$, bờ sông | $x=1$, cái gò | $x=2$, chỗ trũng | $x=3$, bậc cửa |
|---|---:|---:|---:|---:|
| Độ dốc | 6 | 0 | 0 | 6 |
| Độ cao (mét) | **0** | 2,5 | 2 | **4,5** |

Chỗ cao nhất và chỗ thấp nhất đều nằm ở hai đầu. Oliver ôm hộp đi lên ngồi với mèo. Với tấm sắt tây, bản danh sách ấy cũng cho câu trả lời: $V(0)=0$, $V(2)=128$, $V(6)=0$. Mọi cỡ khác, đã thử hay chưa thử, đều đựng được ít hơn.

## Phẳng mới chỉ đáng ngờ

Độ dốc bằng $0$ thì điểm ấy mới đáng ngờ thôi, chưa chắc đã là đỉnh. Đường cong $x^3$ từ dưới đi lên, đến $0$ thì phẳng ra trong một thoáng, rồi lại đi lên, như con đường dốc có chỗ nghỉ chân. Rồi hãy nghĩ đến một máng nước gấp nhọn. Đường cong của cái máng là $|x|$, tức là số $x$ bỏ dấu trừ đi, nên $|-2|=2$ và $|2|=2$. Tại đáy máng hoàn toàn không có độ dốc: tính từ bên trái được toàn $-1$, tính từ bên phải được toàn $1$. Vì vậy những chỗ gãy góc cũng phải ghi vào danh sách.

![Hình 5. Phẳng mà không phải đỉnh. Chỗ thấp nhất mà không có độ dốc. Chỗ cao nhất mà vẫn dốc, vì đó là đầu mút.](figs/05-vi.svg)

Bản danh sách ấy cũng tìm được vận tốc rẻ nhất cho một con tàu. Một chiếc tàu hơi nước nhỏ mỗi giờ đốt $100$ kilôgam than cho nồi hơi và đèn đóm, và nếu chạy $v$ kilômét một giờ thì đốt thêm $v^2$ kilôgam nữa. Đi một kilômét mất $\frac1v$ giờ, vậy mỗi kilômét tốn $\frac{100}v+v$ kilôgam. Oliver bảo càng chậm càng tiết kiệm. Nhưng tàu chạy chậm thì nồi hơi phải cháy lâu hơn. Độ dốc là $-\frac{100}{v^2}+1$, và bằng $0$ ở $v=10$.

| Vận tốc (km/h) | 5 | 8 | 10 | 12,5 | 20 |
|---|---:|---:|---:|---:|---:|
| Than cho một kilômét (kg) | 25 | 20,5 | **20** | 20,5 | 25 |

![Hình 6. Lượng than cho một kilômét khi chạy từ 5 đến 20 kilômét một giờ. Ở 10 đường cong nằm ngang, còn hai đầu đều tốn hơn.](figs/06-vi.svg)

Đỉnh phẳng còn tặng thêm một món quà. Quanh $2$, thể tích hộp hầu như không đổi. Kéo có lỡ lệch đi một milimét thì Oliver cũng chỉ mất một phần tư xentimét khối, cỡ một mẩu vụn bánh.

## Con đường đã đi

![Hình 7. Từ tấm sắt tây đến danh sách những điểm đáng ngờ.](figs/07-vi.svg)

Cái bánh được ăn ngay trên bậc cửa, và cái hộp bỏ không chưa đầy một phút. Euclid to hơn $128$ xentimét khối nhiều, và mèo ta ngồi luôn vào đó.

::: {.verse}
**Bản danh sách**

| Đi tìm chỗ cao nhất,
| Đừng leo hết làm chi.
| Viết một tờ danh sách,
| Rồi cứ thế mà đi.
|
| Chỗ nào phẳng, ghi lại,
| Chỗ gãy góc, ghi vào.
| Hai đầu đường, nhớ nhé,
| Dốc cũng chẳng làm sao.
|
| Đo từng nơi rồi chọn,
| Nơi cao nhất là đây.
| Nếu có mèo ngồi sẵn
| Thì xin chỗ khác ngay.
:::

Với cái hộp, ta biết công thức, và công thức chỉ cho ta chỗ phẳng nằm ở đâu. Nhưng giả sử có người giấu công thức đi, chỉ bảo rằng: có một thứ đã đi lên, rồi về sau lại ở đúng độ cao cũ. Sáng chủ nhật nào trong chảo ở bếp cũng có một thứ như thế. Liệu dọc đường có buộc phải có một chỗ phẳng không, dù chẳng ai chỉ ra được ở đâu?

## Bí mật toán học

> **Cực đại địa phương.** Cho hàm số $f$ có tập xác định $D$, và $c$ thuộc $D$. Hàm số có cực đại địa phương tại $c$ nếu có $\delta>0$ sao cho $f(x)\le f(c)$ với mọi $x$ thuộc $D$ mà $|x-c|<\delta$. Thay bằng $\ge$ thì được cực tiểu địa phương.
>
> **Định lý Fermat.** Cho $f$ xác định trên một khoảng chứa $c$. Nếu $f$ có cực đại hoặc cực tiểu địa phương tại $c$, và $f$ khả vi tại $c$, thì $f'(c)=0$. Điều ngược lại không đúng.
>
> **Tìm trên đoạn $[a;b]$.** Cho $f$ liên tục trên $[a;b]$ và khả vi trong $(a;b)$. Khi đó giá trị lớn nhất và giá trị nhỏ nhất đều tồn tại. Mỗi giá trị ấy đạt được tại $a$, tại $b$, hoặc tại một điểm dừng, tức là một điểm $c$ trong $(a;b)$ có $f'(c)=0$. Nếu tại vài điểm bên trong không có đạo hàm thì các điểm ấy cũng phải ghi vào danh sách.

Tập xác định là tập hợp mọi số $x$ thay vào được. "Liên tục" nghĩa là không có chỗ nhảy, "khả vi" nghĩa là có đạo hàm, tức là có độ dốc. Hai vạch trong $|x-c|$ chỉ khoảng cách từ $x$ đến $c$. Ngoặc vuông của đoạn $[a;b]$ nói rằng hai đầu mút được tính vào, ngoặc tròn của khoảng $(a;b)$ nói rằng không.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $f'(c)=0$ tại một đỉnh ở bên trong | Bước sang phải hay sang trái đều đi xuống | Tìm cỡ tốt nhất mà không phải thử hết |
| Cực đại địa phương | Cái gò trên đường | Biết rằng "cao nhất" chỉ là so với quanh đó |
| Hai đầu mút | Mèo ngồi trên bậc cửa | Khỏi bỏ sót chỗ cao nhất |
| Điểm dừng mới chỉ đáng ngờ | Chỗ nghỉ chân giữa dốc | Kiểm tra rồi hẵng tin |
| Chỗ gãy góc | Nếp gấp của máng nước | Cũng ghi vào danh sách |

## Thử nghĩ xem

1. Có $40$ mét hàng rào để quây một mảnh đất hình chữ nhật cạnh bờ sông. Phía sông không cần rào. Mảnh đất lớn nhất có các cạnh dài bao nhiêu?
2. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $x^3-3x$ trên $[0;2]$.
3. Oliver đi từ $0$ đến $1$ trên con đường $f(x)=x$. Chỗ cao nhất là $1$, mà độ dốc ở đó bằng $1$. Thiếu điều kiện nào của định lý Fermat?

::: {.answers}
**Lời giải.** 1. Nếu hai cạnh vuông góc với bờ sông dài $x$ thì cạnh thứ ba dài $40-2x$, và diện tích là $x(40-2x)$. Độ dốc là $40-4x$, bằng $0$ ở $x=10$. Hai đầu $0$ và $20$ cho diện tích $0$, nên mảnh đất tốt nhất là $10$ nhân $20$ mét, rộng $200$ mét vuông. 2. Đạo hàm là $3x^2-3$, ở bên trong chỉ bằng $0$ tại $1$. Các điểm $0$, $1$, $2$ cho các giá trị $0$, $-2$, $2$. Giá trị lớn nhất là $2$, ở đầu mút, giá trị nhỏ nhất là $-2$. 3. Điểm $1$ là đầu mút. Định lý cần một khoảng chứa $c$, để bước được về cả hai phía.
:::

## Ghi chú lịch sử

**Cãi nhau vì một đường thẳng.** Pierre de Fermat có một phương pháp tìm giá trị lớn nhất, giá trị nhỏ nhất và tiếp tuyến, và ông gửi cho các nhà toán học ở Paris. René Descartes phản đối. Ông tự hào về cuốn sách hình học của mình, và thấy phương pháp này làm cho cuốn sách kém quan trọng đi. Roberval và Étienne Pascal cũng nhảy vào cuộc cãi nhau, cuối cùng người ta mời Girard Desargues làm trọng tài. Fermat đúng. Descartes viết rằng phương pháp ấy rất hay, và nếu ngay từ đầu được giải thích như thế thì ông đã chẳng phản đối chút nào. Họ cãi nhau vì đường thẳng tiếp xúc với một đường cong. Ở trên đỉnh, đường thẳng ấy nằm ngang.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Pierre de Fermat", MacTutor History of Mathematics Archive.*
