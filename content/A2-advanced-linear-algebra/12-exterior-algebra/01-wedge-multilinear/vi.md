---
title: Cạnh trái, cạnh phải
form: 2
quote: "Tôi chưa làm mất kiện nào bao giờ. Chỉ có hai lần đếm lại thì thấy ít hơn số đã có."
by: "Bác gác kho, vào dịp kiểm kê cuối năm"
---

Tối thứ Hai, bác gác kho của Xưởng Tối cộng sổ xong thì thấy phòng bưu kiện chẳng có miếng đồng nào. Lúc ấy bác đang đứng ngay trên một miếng.

Phòng bưu kiện là chỗ thang máy dừng cuối cùng. Trong phòng có một cái bàn dài, một ngọn đèn, rất nhiều dây buộc, và nền lát gạch vuông. Bác gác kho đã có tuổi, mặc áo khoác xanh xám, tai giắt bút chì, thứ gì đưa xuống đây bác cũng viết cho một cái nhãn. Mỗi năm một lần bác kiểm kê hết thảy. Việc này mất một tuần: món nào cũng phải có hai người đếm, rồi bác cộng hai số lại, chia đôi. Năm nay hai người ấy là cô bé Alice và cậu bạn Oliver.

Hai bạn bắt đầu bằng một món dễ, một tấm đồng nằm phẳng trên nền, bốn cạnh thẳng mà xiên xiên. Alice đo từ bên phải, Oliver đo từ bên trái, và cả hai cùng dùng quy tắc in ở mặt trong bìa sổ. Alice ghi $5$. Oliver ghi $-5$. Cộng lại được $0$, chia đôi vẫn là $0$. Bác gác kho rất tin cuốn sổ của mình. Bác viết lên một cái nhãn mấy chữ *Không có đồng*, rồi nhìn quanh tìm chỗ để buộc.

Một tấm đồng làm sao mà ít hơn cả không có gì? Và ai lại đi in vào sổ một quy tắc như thế?

## Năm viên gạch, hay âm năm viên

Muốn biết một tấm như vậy, chỉ cần biết hai cạnh xuất phát từ một góc. Đặt góc ấy đúng vào chỗ các đường gạch cắt nhau. Cạnh $u$ đi sang ngang hai viên và lên một viên. Cạnh $v$ sang ngang một viên và lên ba viên. Vậy $u=(2,1)$ và $v=(1,3)$. Quy tắc in trong bìa sổ là: số ngang của cạnh đầu nhân số dọc của cạnh sau, trừ đi số dọc của cạnh đầu nhân số ngang của cạnh sau.

| Ai đo | Cạnh đầu | Cạnh sau | Tính theo quy tắc | Ghi sổ |
|---|---|---|---|---:|
| Alice | $u=(2,1)$ | $v=(1,3)$ | $2\cdot3-1\cdot1$ | $5$ |
| Oliver | $v=(1,3)$ | $u=(2,1)$ | $1\cdot1-3\cdot2$ | $-5$ |

Số $5$ là đồng thật. Tấm đồng nằm lọt trong một hình chữ nhật $3$ nhân $4$ viên gạch, và phần thừa ở các góc thì cắt ra đếm được: hai tam giác $1$ viên, hai tam giác $1\frac12$ viên và hai viên nguyên. Tất cả là $7$, mà $12-7=5$.

![Hình 1. Tấm đồng trên nền gạch. Các góc màu nhạt cộng lại là 7 viên, vậy tấm đồng chiếm 5 viên.](figs/01-vi.svg)

Dấu trừ nói một chuyện khác. Đặt bàn tay lên cạnh đầu rồi xoay sang cạnh sau theo lối gần hơn. Tay Alice xoay ngược chiều kim đồng hồ, tay Oliver xoay cùng chiều. Như vậy quy tắc trả lời hai câu hỏi một lúc. Độ lớn cho biết tấm đồng phủ mấy viên gạch, còn dấu cho biết ta đã xoay chiều nào. Một số như thế gọi là **diện tích có dấu**, và ta viết $f(\text{cạnh đầu},\text{cạnh sau})$. Ở đây $f(u,v)=5$ và $f(v,u)=-5$.

![Hình 2. Vẫn một tấm đồng ấy, vẽ hai lần. Từ u sang v, tay xoay ngược chiều kim đồng hồ. Từ v sang u thì xoay cùng chiều.](figs/02-vi.svg)

## Tấm thảm kéo ra rồi kéo về

Oliver đã định gạch một đường thật dài cho hết các dấu trừ. Bác gác kho đưa bút chì cho cậu mượn, nhưng Alice bảo cậu đếm thêm một món đã.

Sau bàn có một tấm thảm. Mép trước của nó cũng là $u=(2,1)$ như lúc nãy. Đẩy mép ấy dọc theo $v$ thì thảm phủ $5$ viên gạch, đúng bằng tấm đồng. Từ đó lại kéo về theo $w=(-1,-2)$, tức là lùi lại và hơi lệch sang trái. Trên đường về, mép thảm đi qua $3$ viên gạch và để lộ chúng ra. Đẩy ra rồi kéo về như thế cũng bằng đẩy một lần theo $v+w=(0,1)$, thẳng lên một viên.

| Mép $u$ được đẩy theo | Đi qua mấy viên | Kể cả dấu |
|---|---:|---:|
| $v=(1,3)$ | 5 | 5 |
| $w=(-1,-2)$ | 3 | −3 |
| cả hai, tức là $v+w=(0,1)$ | 2 | 2 |

![Hình 3. Mép thảm đi ra theo v, trở về theo w. Hai tam giác tô đậm bằng nhau. Tấm thảm ở hàng cuối có hai cạnh u và v + w.](figs/03-vi.svg)

Tấm thảm ở hàng cuối thì cứ nhìn xuống nền mà đếm: $2$ viên. (Hình 3 tô đậm hai tam giác hẹp bằng nhau. Lúc kéo về, thảm để lộ thừa tam giác bên trái và để lộ thiếu tam giác bên phải.) Nếu giữ dấu thì cột cuối đúng, vì $5-3=2$. Nếu bỏ dấu, bác gác kho sẽ phải tin rằng $5+3=2$, mà chuyện ấy thì đến cuốn sổ cũng chưa bao giờ bắt bác tin.

::: {.verse}
**Tấm thảm**

| Đẩy ra, thảm phủ kín sàn,
| Năm ô khuất hẳn dưới ngàn hoa thêu.
| Kéo về ba, phủ bao nhiêu?
| Hai ô là đúng, dẫu nhiều kẻ sai.
| Có anh cộng tuốt cả hai:
| Tám ô vào sổ, ngáp dài: thế xong.
| Hôm sau giở thảm ngồi trông:
| Sáu ô trong sổ mà không thấy gì.
:::

Vậy phải có dấu thì quy tắc mới công bằng với từng cạnh. Công bằng ở đây gồm hai điều, trong lúc cạnh kia được giữ yên. Một cạnh dài gấp đôi thì kết quả gấp đôi. Một cạnh là tổng của hai cạnh thì kết quả là tổng của hai kết quả. Đó chính là tuyến tính, một lần cho chỗ thứ nhất và một lần cho chỗ thứ nhì. Quy tắc có hai chỗ như vậy gọi là **song tuyến tính**. Có $k$ chỗ thì gọi là **$k$-tuyến tính**, và tên chung cho tất cả là **đa tuyến tính**.

## Dấu từ đâu ra

Với diện tích, ta còn mong một điều nữa. Nếu ai đó đưa cùng một cạnh hai lần thì tấm ấy không có bề ngang, và kết quả phải là $0$.

Giáo sư Abel vừa xuống bằng chuyến thang máy cuối để xem việc kiểm kê đến đâu. Ông xin một cái nhãn trắng, và chỉ viết lên đó hai điều mong muốn ấy: công bằng với từng cạnh, và cho $0$ khi hai cạnh bằng nhau. Rồi ông hỏi, với một quy tắc như thế, đổi chỗ hai cạnh thì sao. Trên nhãn không có chữ nào nói đến chuyện đổi dấu. Oliver tìm ra câu trả lời bằng một mẹo nhỏ: cậu đưa cạnh $v+w$ hai lần. Kết quả phải là $0$. Nhưng quy tắc đã công bằng thì cũng được phép tách từng tổng ra:

$$\begin{aligned}0&=f(v+w,\,v+w)\\&=f(v,v)+f(v,w)+f(w,v)+f(w,w)\\&=0+f(v,w)+f(w,v)+0.\end{aligned}$$

Vậy $f(w,v)=-f(v,w)$. Đã mong hai điều kia thì không còn cách nào khác. Một quy tắc đa tuyến tính cho $0$ mỗi khi có hai cạnh bằng nhau được gọi là **thay phiên**. Ngày thường, thay phiên là lần lượt làm một việc, như hai người chia nhau canh đêm. Ở đây cộng và trừ thay phiên nhau: cứ mỗi lần hai cạnh đổi chỗ là dấu đổi.

Cũng có những thế giới số mà ở đó $1+1=0$, chẳng hạn chiếc đồng hồ chỉ có hai giờ. Ở đó $-1$ và $1$ là cùng một số, nên chẳng ai thấy được dấu đổi. Trên đồng hồ ấy, hãy lấy quy tắc "số ngang của cạnh này nhân số ngang của cạnh kia". Đổi chỗ hai cạnh thì kết quả giữ nguyên, mà ở đó giữ nguyên cũng chính là đổi dấu. Nhưng đưa cạnh $(1,0)$ hai lần thì nó cho $1$, vậy nó không thay phiên. Vì thế người ta đòi số $0$ trước, rồi dấu tự theo sau.

Hai điều mong muốn ấy còn cho nhiều hơn một cái dấu. Gọi $e_1$ là cạnh sang ngang một viên, $e_2$ là cạnh lên một viên. Khi đó $u=2e_1+e_2$ và $v=e_1+3e_2$. Quy tắc công bằng tách hai tổng thành bốn mảnh:

| | $e_1$ | $3e_2$ |
|---|---|---|
| $2e_1$ | $2\,f(e_1,e_1)=0$ | $6\,f(e_1,e_2)$ |
| $e_2$ | $f(e_2,e_1)=-f(e_1,e_2)$ | $3\,f(e_2,e_2)=0$ |

Cộng lại được $5\,f(e_1,e_2)$. Vậy với hai cạnh này trong mặt phẳng, quy tắc thay phiên nào cũng cho kết quả gấp $5$ lần kết quả của một viên gạch. Nếu một viên gạch được tính là $1$ thì đó đúng là quy tắc trong bìa sổ. Người thợ in chẳng có gì để chọn.

![Hình 4. Bốn mảnh. Hai mảnh có hai cạnh bằng nhau thì mất. Hai mảnh còn lại là cùng một loại gạch. Từ e₁ sang e₂ tay xoay ngược chiều kim đồng hồ, từ e₂ sang e₁ thì xoay cùng chiều.](figs/04-vi.svg)

## Chồng giấy nghiêng

Nếu cộng vào cạnh này một phần của cạnh kia thì sao? Hãy thay $v$ bằng $v+u$. Quy tắc công bằng, nên $f(u,v+u)=f(u,v)+f(u,u)$, mà số cuối là $0$. Kết quả vẫn là $5$, và với $v-u$ hay $v+100u$ thì cũng vẫn là $5$. Bác gác kho biết chuyện này nhờ những chồng giấy. Đẩy cho chồng giấy nghiêng đi thì mép bên của nó khác trước, nhưng vẫn từng ấy tờ, tờ nào cũng dài như cũ.

![Hình 5. Một chồng giấy nghiêng. Cạnh sau lần lượt là v − u, v và v + u. Đáy và chiều cao không đổi, nên lần nào diện tích cũng là 5.](figs/05-vi.svg)

Cũng mẹo ấy cho biết khi nào quy tắc thay phiên phải bằng $0$. Nếu một cạnh ghép được từ các cạnh kia thì ta cứ bớt dần các phần ấy đi cho đến khi còn vector 0, mà quy tắc công bằng cho $0$ khi có một cạnh không có chiều dài. Vậy các cạnh phụ thuộc tuyến tính thì cho $0$. Ba cạnh cùng nằm trên nền nhà lúc nào cũng phụ thuộc tuyến tính, nên trong mặt phẳng, quy tắc thay phiên nào cho ba cạnh cũng bằng $0$. Chúng tạo thành một chiếc hộp không có chiều cao.

## Ba cạnh, sáu thứ tự

Chiếc hộp trong không gian có ba cạnh ở mỗi góc. Giữ yên một cạnh thì với hai cạnh còn lại, mọi chuyện lại như trên. Vậy mỗi lần hai cạnh đổi chỗ là dấu đổi, và một thứ tự được tính là $1$ hay $-1$ tùy số lần đổi chỗ để trở về $1,2,3$.

| Thứ tự các cạnh | Số lần đổi chỗ hai cạnh kề nhau | Dấu |
|---|---:|---:|
| 1 2 3 | 0 | + |
| 2 1 3 và 1 3 2 | 1 | − |
| 2 3 1 và 3 1 2 | 2 | + |
| 3 2 1 | 3 | − |

Xếp lại khéo thì ít lần, xếp lại vụng thì nhiều lần. Nhưng với một thứ tự đã cho, số lần ấy luôn luôn chẵn, hoặc luôn luôn lẻ. Chương 7 của tập một, tập A1, đã chứng tỏ điều này. Vì vậy dấu không bao giờ lập lờ.

Nếu mỗi cạnh trong ba cạnh là một tổng của $e_1$, $e_2$ và $e_3$ thì quy tắc công bằng tạo ra $3\cdot3\cdot3=27$ mảnh. Mảnh nào có một $e$ xuất hiện hai lần thì bằng $0$. Còn lại $6$ mảnh, mỗi mảnh ứng với một thứ tự trong bảng, kèm theo dấu của nó. Đó chính là định thức của ma trận $3$ nhân $3$ có các hàng là ba cạnh, nhân với giá trị ở chiếc hộp đơn vị. Cũng như thế, với $n$ cạnh trong không gian $n$ chiều, $n^n$ mảnh rút lại còn $n!$, và chỉ có một quy tắc thay phiên, sai khác một số nhân. Nếu hộp đơn vị được tính là $1$ thì quy tắc ấy là định thức, và con số này là **thể tích có dấu** của chiếc hộp.

![Hình 6. Sáu thứ tự của ba cạnh. Mỗi đường nối là một lần đổi chỗ hai cạnh kề nhau, và lần nào cũng đi từ dấu cộng sang dấu trừ.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ hai lần đếm đến một quy tắc.](figs/07-vi.svg)

Oliver trả lại cây bút chì chưa dùng đến. Cậu đo lại tấm đồng theo thứ tự cạnh của Alice. Bác gác kho ghi $5$ và $5$, chia đôi số $10$, rồi gỡ cái nhãn *Không có đồng* ra khỏi khuy áo của chính mình. Xong bác dán lên tường một tờ thông báo.

::: {.verse}
**Thông báo**

| Hai người đếm một tấm
| Phải gọi cạnh như nhau:
| Cạnh nào cùng gọi trước,
| Cạnh nào cùng gọi sau.
|
| Gọi ngược, dấu liền đổi,
| Số viên chẳng hụt hao.
| Một cạnh mà gọi lặp
| Thì chẳng có viên nào.
:::

Sáng thứ Ba, thang máy chở xuống một cái hộp. Dựng cũng không đứng, đặt nằm cũng không yên. Alice tìm một góc hộp và đếm số cạnh xuất phát từ đó. Một, hai, ba, rồi thêm một cạnh nữa. Bốn cạnh thì căng được bao nhiêu tấm khác nhau?

## Bí mật toán học

> **Đa tuyến tính:** ánh xạ $f(v_1,\ldots,v_k)$ nhận $k$ vector của không gian $V$ và cho một số trong trường là $k$-tuyến tính nếu nó tuyến tính ở từng chỗ, khi các vector còn lại được giữ yên.
>
> **Thay phiên:** ánh xạ ấy là thay phiên nếu nó cho $0$ mỗi khi có hai vector bằng nhau.
>
> **Từ đó suy ra:** hai vector đổi chỗ thì giá trị đổi dấu. Cộng một bội của vector này vào vector khác thì giá trị giữ nguyên. Các vector phụ thuộc tuyến tính thì giá trị là $0$.
>
> **Số vector bằng số chiều:** trên không gian có cơ sở $e_1,\ldots,e_n$, mọi ánh xạ $n$-tuyến tính thay phiên đều có dạng $f(v_1,\ldots,v_n)=\det(M)\cdot f(e_1,\ldots,e_n)$. Các hàng của $M$ là tọa độ của các $v_i$.

Tất cả những điều này đúng trên mọi trường. Trên một trường có $1+1=0$ thì chuyện đổi dấu không nói lên gì, chỉ điều kiện về hai vector bằng nhau mới đủ mạnh. Nếu bỏ chữ thay phiên thì có nhiều quy tắc hơn hẳn: một ánh xạ $k$-tuyến tính trên không gian $n$ chiều được tự do chọn $n^k$ giá trị, mỗi giá trị cho một dãy $k$ vector cơ sở.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Diện tích có dấu | Tấm đồng đo từ bên phải và từ bên trái | Biết một lúc cả độ lớn lẫn chiều xoay |
| Đa tuyến tính | Tấm thảm đẩy ra rồi kéo về | Cộng diện tích từng mảnh một |
| Thay phiên | Một cạnh đưa vào hai lần | Chỉ mong một điều mà dấu tự theo sau |
| Cạnh phụ thuộc thì cho 0 | Chiếc hộp không có chiều cao | Nhận ra các cạnh cùng nằm trong một mặt phẳng |
| Cộng cạnh này vào cạnh kia | Chồng giấy nghiêng | Đổi cạnh mà không đổi diện tích |
| Định thức | Quy tắc người thợ in buộc phải in | Thể tích có dấu của chiếc hộp $n$ cạnh |

## Thử nghĩ xem

1. Một quy tắc thay phiên cho ba cạnh trong không gian cho giá trị $2$ ở $e_1,e_2,e_3$. Ở $e_3,e_1,e_2$ nó cho bao nhiêu? Còn ở $e_1+e_2,\ e_2,\ e_3$?
2. Với một quy tắc $3$-tuyến tính trên mặt phẳng, ta được chọn bao nhiêu giá trị? Nếu nó phải thay phiên thì được chọn bao nhiêu?
3. Giả sử quy tắc trong sổ luôn cho diện tích không dấu, và bác gác kho muốn cộng hai tấm $v$ và $w$ có chung cạnh $u$. Sổ của bác sẽ sai ở đâu?

::: {.answers}
**Lời giải.** 1. Cả hai lần đều là $2$. Thứ tự $3,1,2$ cần hai lần đổi chỗ, mà đổi dấu hai lần thì trở về như cũ. Ở trường hợp sau, ta chỉ cộng một cạnh cơ sở vào một cạnh khác, và việc đó không làm thay đổi gì. 2. Không có điều kiện thì được chọn $2\cdot2\cdot2=8$ giá trị, mỗi giá trị cho một dãy ba cạnh lấy từ $e_1$ và $e_2$. Dãy nào cũng có một cạnh lặp lại, nên quy tắc thay phiên bằng $0$ ở khắp nơi, chẳng còn gì để chọn. 3. Nếu $v$ và $w$ chỉ về hai phía khác nhau của cạnh $u$ thì hai diện tích vẫn bị cộng vào nhau, dù thảm đã được kéo về. Với $5$ và $3$, bác sẽ ghi $8$ viên, trong khi trên nền chỉ có $2$.
:::

## Ghi chú lịch sử

**Dấu có trước, số 0 theo sau.** Alexandre-Théophile Vandermonde chỉ viết bốn bài báo toán học. Bài cuối, về phép khử, in năm 1772. Những người đi trước dùng định thức như một công cụ để giải phương trình, còn ông xem định thức là một hàm có những tính chất riêng. Ông chỉ ra điều gì xảy ra khi đổi chỗ hai hàng hay hai cột, rồi từ đó suy ra định thức có hai hàng giống nhau thì bằng $0$. Trong câu chuyện của chúng ta, số 0 có trước và dấu theo sau. Còn cái định thức ngày nay mang tên ông thì không có trong bài nào của cả bốn bài ấy. Lebesgue đoán rằng ai đó đã đọc nhầm ký hiệu của ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Alexandre-Théophile Vandermonde", MacTutor.*

**Người phản biện khó tính.** Lấy sáu mảnh của một định thức rồi bỏ hết dấu trừ, ta được cái gọi là permanent. Thomas Muir dùng từ này theo nghĩa ấy năm 1882. Từ này vốn của Cauchy, người đã viết về những hàm đối xứng "permanentes" năm 1812. Sang thế kỷ 20, Henryk Minc viết về permanent, và một người phản biện đã mắng ông vì tội bịa ra cái tên lố bịch đó. Đổi chỗ hai hàng thì permanent giữ nguyên, nhưng có hai hàng giống nhau thì nó vẫn chưa chắc bằng $0$.

*Nguồn: J. Miller (chủ biên), "Earliest Known Uses of Some of the Words of Mathematics (P)", MacTutor.*
