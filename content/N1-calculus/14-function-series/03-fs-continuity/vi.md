---
title: Đồi trơn không sinh ra vách đá
form: 2
quote: "Đến nay đã có mười bốn gói gửi tới. Dây buộc thì tôi dùng cả đời không hết."
by: "Bác Vessolm, nói với người đưa thư"
---

Tờ giấy trên cổng viết: *Ai đem tới những mô hình không có bước nhảy, có một ngày chung cho mọi chỗ, mà bản vẽ lại có vách đá, tôi tặng con dao nạo tốt nhất của tôi.* Bên dưới là chữ ký của bác Vessolm. Cậu Oliver lần nào đi ngang cũng dừng lại đọc. Cậu thích con dao ấy lắm. Tối thứ ba, cậu mang đến một gói của chính mình.

Trong gói là một loạt mô hình cho tấm ván dài 100 xentimét. Từ đầu ván đến chỗ 50, mặt đất cao 0. Từ đó có một con dốc, ngày $n$ dài $\frac{20}n$ xentimét, dẫn lên một mặt bằng cao 30. Ngày 1 còn phải đi 20 xentimét trên dốc, ngày 4 chỉ còn 5, ngày 20 còn đúng 1. Không mô hình nào có bước nhảy. Còn bản vẽ thì có vách đá 30 xentimét: cho đến chỗ 50 độ cao là 0, qua khỏi chỗ ấy thì ở đâu cũng cao 30.

![Hình 1. Con dốc của Oliver trong ngày 1, ngày 4, ngày 20, và bản vẽ có vách đá.](figs/01-vi.svg)

| Khe hở so với bản vẽ (cm) | tại 50 | tại 51 | tại 52 | tại 60 |
|---|---:|---:|---:|---:|
| Ngày 1 | 0 | 28,5 | 27 | 15 |
| Ngày 4 | 0 | 24 | 18 | 0 |
| Ngày 20 | 0 | 0 | 0 | 0 |

Vách đá có rồi, hàng cuối của bảng cũng toàn số 0. "Chỉ cần dốc đủ đứng và chờ đủ lâu là được," Oliver nói, rồi chìa tay xin con dao.

## Ở độ cao mười lăm xentimét

Bác Vessolm rút cây bút chì gài sau tai. Bác bảo: một mô hình không có bước nhảy, đầu này cao 0, đầu kia cao 30, thì dọc đường phải có chỗ cao 15 (Chương 6). Tại chỗ ấy bản vẽ ghi gì? Bản vẽ chỉ biết có 0 và 30. Vậy khe hở ở đó là 15 xentimét, ngày 20 cũng thế mà ngày 2000 cũng thế. Cô bé Alice tìm ra ngay chỗ ấy: chính giữa con dốc, tại $50+\frac{10}n$.

Một ngày cho mọi chỗ nghĩa là: bạn nêu một độ rộng nhỏ bao nhiêu cũng được, 10 xentimét cũng được, thì đều có một ngày mà từ đó trở đi khe hở *ở khắp nơi* nhỏ hơn độ rộng ấy. Ta gọi tắt đó là **ngày chung**, còn tên chính thức là **hội tụ đều** (Truyện 14.2). Mấy con dốc của Oliver không có ngày chung, và đấy không phải lỗi của cậu. Mô hình nào đã không có bước nhảy thì trước vách đá 30 xentimét, thế nào cũng có chỗ lệch ít nhất 15 xentimét.

![Hình 2. Dải trải 10 xentimét về mỗi phía của bản vẽ. Đường cong nằm gọn trong dải thì phải nhảy từ phần dưới lên phần trên.](figs/02-vi.svg)

Vậy ai mang vách đá đến cũng không lấy được con dao. Nhưng một bản vẽ còn có thể rách theo những kiểu dữ dội hơn, chẳng hạn độ cao cứ rung mỗi lúc một nhanh khi tới gần một chỗ mà không ổn định ở đó. Cần một lý do không phụ thuộc vào hình dạng của vết rách. Lý do ấy cho ta định lý chính của chương này:

**Các mô hình không có bước nhảy mà có ngày chung thì bản vẽ cũng không có bước nhảy.** Nói bằng từ ngữ của Chương 5: nếu các hàm số liên tục hội tụ đều thì giới hạn của chúng liên tục.

## Ba bước

Trên bản vẽ, lấy một chỗ $c$ và một chỗ $x$ ở gần đó. Ta muốn chứng tỏ hai độ cao trong bản vẽ gần nhau, chẳng hạn cách nhau chưa đến 3 xentimét. Nhưng về bản vẽ, ta chưa biết gì. Ta chỉ biết về các mô hình. Vì thế từ bản vẽ ta xuống một mô hình, đi dọc mô hình ấy, rồi lên lại.

| Bước | Từ | Đến | Vì sao chưa đến 1 cm |
|---|---|---|---|
| 1 | bản vẽ tại $x$ | mô hình tại $x$ | có ngày chung |
| 2 | mô hình tại $x$ | mô hình tại $c$ | mô hình này không có bước nhảy, và $x$ đủ gần $c$ |
| 3 | mô hình tại $c$ | bản vẽ tại $c$ | có ngày chung |

Cộng lại là chưa đến 3 xentimét. Nếu ai đòi 3 milimét, mỗi bước được một milimét. Ai nêu độ rộng nào, mỗi bước nhận một phần ba độ rộng ấy.

![Hình 3. Từ bản vẽ tại x xuống mô hình, đi dọc mô hình đến c, rồi lên lại bản vẽ.](figs/03-vi.svg)

Ở đây thứ tự chọn lựa rất đáng để ý. Chọn ngày trước, và ngày ấy dùng được cho mọi chỗ. Có ngày thì có một mô hình cố định. Lúc đó ta mới hỏi $x$ phải gần $c$ đến mức nào, và chỉ hỏi riêng mô hình ấy thôi.

Không có ngày chung thì sao? Hãy thử với tấm ván đã nạo, ngày $n$ có độ cao $x^n$ mét. Vách đá nằm ở mép cuối, $c=1$. Ngày 22, lấy $x=0{,}999$. Bước 2 ổn, từ 0,978 đến 1. Bước 3 cũng ổn, từ 1 đến 1. Nhưng bước 1 đi từ 0 trên bản vẽ lên tận 0,978 trên mô hình. Vậy ta chờ đến ngày 5000. Bây giờ tại $x$ ấy mô hình chỉ còn cao 0,007, bước 1 đã ổn. Nhưng bước 2 lại phải leo từ 0,007 lên 1. Nếu đưa $x$ lại gần mép hơn, đến 0,99999, thì bước 2 ổn, từ 0,951 đến 1, còn bước 1 lại hỏng. Được bước này thì hỏng bước kia, cứ thế mãi. Có ngày chung thì bước 1 ổn với mọi $x$ cùng một lúc, và ta chỉ còn phải lo bước 2.

::: {.verse}
**Ba bước ngắn**

| Bản vẽ, đâu dám bước,
| E chỗ rách ở trên.
| Tôi xuống mô hình trước,
| Đi một đoạn, lại lên.
|
| Ba bước đều thật ngắn,
| Mỗi bước một phần ba.
| Hai đầu gần đến thế,
| Kẽ nứt nào lọt qua?
:::

Đọc ngược định lý lại, ta còn đỡ được việc. Bản vẽ của tấm ván đã nạo có vách đá, mà các mô hình thì không. Vậy các mô hình ấy không có ngày chung, khỏi phải đi tìm kẻ đến muộn nào.

## Gói hàng có con chuột chũi

Gói tiếp theo không ghi tên người gửi. Bên trong là tấm ván có con chuột chũi: ngày $n$ có một cái ụ cao nửa mét ở chỗ $\frac1n$, còn bản vẽ là một nền phẳng. Mảnh giấy kèm theo viết: "Bản vẽ không rách, vậy phải có ngày chung."

Đó là định lý bị lật ngược, và lật ngược lại thì sai. Ngày nào khe hở lớn nhất cũng là nửa mét. Có ngày chung thì bản vẽ không rách, nhưng bản vẽ không rách chưa chắc đã có ngày chung.

Có thể hứa thêm điều gì để chiều ngược lại cũng đúng không? Đã có hai tấm ván bị hỏng, mỗi tấm một lỗi. Trên tấm ván của con chuột chũi, độ cao không phải chỉ có giảm: có chỗ lên rồi sau lại xuống. Trên tấm ván đã nạo, độ cao chỉ giảm, nhưng bản vẽ lại có bước nhảy. Nếu *cả hai* lỗi đều không có, và tấm ván có đủ hai mép, thì có ngày chung. Đó là **định lý Dini**. Các mô hình và bản vẽ đều không có bước nhảy, tấm ván là một đoạn có đủ hai mép, và ở mọi chỗ độ cao chỉ giảm theo ngày, hoặc ở mọi chỗ độ cao chỉ tăng.

Đây là lý do, với độ rộng 1 xentimét và độ cao chỉ giảm. Giả sử không có ngày chung. Thế thì ngày nào cũng còn một kẻ đến muộn, tức một chỗ có khe hở từ 1 xentimét trở lên. Hãy đánh dấu tất cả lên ván. Bây giờ ta cần một điều của Chương 3. Chia đôi tấm ván. Có một nửa chứa kẻ đến muộn của vô số ngày. Lại chia đôi nửa ấy, và cứ thế tiếp tục. Các khúc co dần về một chỗ $c$. Sát quanh $c$, gần bao nhiêu cũng được, luôn có kẻ đến muộn của những ngày mỗi lúc một xa.

Nhưng chính chỗ $c$ cũng có ngày xong, giả sử là ngày 40. Mô hình ngày 40 không có bước nhảy, bản vẽ cũng không, nên trong một khúc nhỏ quanh $c$ khe hở cũng chưa đến 1 xentimét. Vì độ cao chỉ giảm dần về phía bản vẽ, khe hở ấy về sau không rộng ra nữa. Từ ngày 40, trong khúc này không còn ai muộn. Thế mà đúng trong khúc này lại phải có kẻ đến muộn của những ngày sau. Mâu thuẫn. Vậy phải có ngày chung.

![Hình 4. Quanh c, khe hở ngày 40 nhỏ hơn độ rộng đã nêu và chỉ hẹp thêm. Những kẻ đến muộn không còn chỗ để tụ lại.](figs/04-vi.svg)

## Căn bậc hai không cần phím căn

Gói cuối cùng rất mỏng. Trong đó là một quy tắc cho chiếc máy tính của một trường học, loại máy chỉ có phím cộng, trừ, nhân và chia đôi. Máy phải tính được $\sqrt x$ với mọi $x$ từ 0 đến 1. Bắt đầu với $p=0$, rồi mỗi ngày thay

$$p\quad\text{bằng}\quad p+\tfrac12\,(x-p^2).$$

| Ngày | $x=0{,}04$ | $x=0{,}25$ | $x=1$ | khe hở lớn nhất trên ván |
|---:|---:|---:|---:|---:|
| 1 | 0,020 | 0,125 | 0,500 | 0,500 |
| 2 | 0,040 | 0,242 | 0,875 | 0,259 |
| 4 | 0,077 | 0,406 | 1,000 | 0,134 |
| 8 | 0,136 | 0,493 | 1,000 | 0,068 |
| 16 | 0,187 | 0,500 | 1,000 | 0,034 |

Các căn đúng là 0,2; 0,5 và 1. Nếu $p$ còn dưới căn thì $x-p^2$ lớn hơn 0, và $p$ tăng. Có khi nào tăng quá không? Vì $x-p^2=(\sqrt x-p)(\sqrt x+p)$, khoảng cách mới đến căn bằng khoảng cách cũ nhân với một số:

$$\sqrt x-p_{\text{mới}}=(\sqrt x-p)\Big(1-\tfrac12(\sqrt x+p)\Big).$$

Cả $\sqrt x$ lẫn $p$ đều không quá 1, nên số trong ngoặc nằm giữa 0 và 1. Khoảng cách không xuống dưới 0 và cũng không lớn thêm. Vậy tại mỗi $x$, các số tăng dần mà vẫn ở dưới căn, nên có giới hạn. Đến giới hạn thì không còn gì để cộng thêm, tức là $x-p^2=0$, và giới hạn chính là $\sqrt x$. Mô hình của mỗi ngày là một đa thức theo $x$, không có bước nhảy, mà hàm căn cũng không. Định lý Dini bảo rằng có ngày chung. Bảng số thì cho biết ngày ấy đến chậm: sau 16 ngày, có chỗ khe hở vẫn còn 0,034. Nhưng muốn chính xác đến đâu, nhà trường cũng định trước được số bước, chưa cần biết người ta sẽ bấm số nào.

![Hình 5. Các mô hình của căn bậc hai trong ngày 1, 2, 4 và 16. Ở mọi chỗ, chúng cao dần lên mà vẫn nằm dưới căn.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Có ngày chung thì đi đến được bản vẽ không rách. Lối về chỉ mở khi có thêm những lời hứa của Dini.](figs/06-vi.svg)

Bác Vessolm gỡ tờ giấy trên cổng, con dao vẫn là của bác. Sau cánh cổng, người đưa thư còn để lại một gói nữa, nhỏ mà nặng, trong có một cục đất sét và một câu: *Mỗi ngày hãy cân tôi, rồi cân cả bản vẽ.* Các mô hình đã truyền cho bản vẽ mặt đất liền lạc. Vậy cân nặng có truyền sang luôn không?

## Bí mật toán học

> **Định lý (giới hạn liên tục).** Nếu mỗi $f_n$ liên tục trên $D$ và $f_n\to f$ hội tụ đều trên $D$, thì $f$ liên tục trên $D$.
>
> **Chứng minh trong một dòng.** $|f(x)-f(c)|\le|f(x)-f_N(x)|+|f_N(x)-f_N(c)|+|f_N(c)-f(c)|$. Cho $\varepsilon>0$, chọn $N$ để số hạng đầu và số hạng cuối nhỏ hơn $\frac{\varepsilon}3$ với mọi $x$. Sau đó chọn $\delta>0$ để số hạng giữa nhỏ hơn $\frac{\varepsilon}3$ với mọi $x$ thuộc $D$ mà $|x-c|<\delta$.
>
> **Đọc ngược lại.** Nếu mọi $f_n$ liên tục mà $f$ không liên tục, thì hội tụ ấy không phải là hội tụ đều.
>
> **Định lý Dini.** Cho $f_n$ và $f$ liên tục trên đoạn $[a;b]$, và $f_n\to f$ hội tụ điểm. Nếu tại mọi $x$ các số $f_n(x)$ không bao giờ tăng theo $n$, hoặc tại mọi $x$ chúng không bao giờ giảm, thì hội tụ ấy là hội tụ đều.

Dòng chứng minh chính là chuyến đi ba bước, còn $\varepsilon$ là độ rộng người ta nêu ra. Chữ $\delta$ (delta) cho biết $x$ phải gần $c$ đến mức nào. Số này được phép phụ thuộc vào $N$, vì $N$ đã chọn trước. Trong định lý Dini, điều kiện nào cũng cần. Các hàm số $x^n$ giảm trên $[0;1]$, nhưng giới hạn có bước nhảy. Trên $[0;1)$ giới hạn liên tục, nhưng thiếu mất một đầu. Con chuột chũi trên $[0;1]$ có đủ mọi thứ, trừ việc chỉ giảm. Còn nếu cho phép các mô hình có bước nhảy, hãy lấy $f_n$ bằng 1 khi $0<x<\frac1n$ và bằng 0 ở mọi chỗ khác. Tại mỗi chỗ, độ cao giảm về 0, nhưng ngày nào khe hở lớn nhất cũng là 1.

## Sổ tay của Alice

| Ý | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Vách đá không lọt vào được | Ở độ cao 15, bản vẽ còn cách 15 | Thấy định lý ngay trên một con dốc |
| Ba bước | Xuống mô hình, đi dọc, rồi lên lại | Chứng minh điều gì đó về một giới hạn mà ta chỉ biết qua các mô hình |
| Ngày trước, khoảng cách sau | Mô hình cố định rồi $x$ mới lại gần | Tìm ra chỗ trong chứng minh có dùng chữ "đều" |
| Đọc ngược lại | Bản vẽ rách của những mô hình trơn | Biết ngay là không có ngày chung |
| Chiều ngược lại sai | Gói hàng có con chuột chũi | Không lật ngược một định lý khi chưa có lý do |
| Dini | Kẻ đến muộn không còn chỗ tụ lại | Có sẵn ngày chung khi các mô hình chỉ giảm hoặc chỉ tăng |

## Thử nghĩ xem

1. Một mô hình không có bước nhảy, đầu này cao 0, đầu kia cao 8 xentimét. Bản vẽ chỉ có hai độ cao 0 và 8. Khe hở lớn nhất có thể nhỏ đến đâu?
2. Trên $[0;1]$, các mô hình đã nạo $x^n$ không có ngày chung. Chỉ nhìn bản vẽ, không cần bảng số, bạn có thấy được không?
3. Oliver có những mô hình mà ngày nào cũng có bước nhảy, và chúng có ngày chung. Bản vẽ có buộc phải có bước nhảy không?

::: {.answers}
**Lời giải.** 1. Không dưới 4 xentimét, vì có chỗ mô hình cao 4, và ở đó bản vẽ cách 4. Con số 4 đạt được: hãy đặt một con dốc ngắn sao cho điểm giữa của dốc nằm đúng chỗ vách đá. 2. Có. Bản vẽ bằng 0 trước mép cuối và bằng 1 tại mép cuối, tức là có bước nhảy, còn mỗi $x^n$ thì không. Nếu có ngày chung thì không thể như thế. 3. Không. Ngày $n$, hãy lấy một nền phẳng có một bậc cao $\frac1n$. Khe hở lớn nhất không quá $\frac1n$, và bản vẽ phẳng lì. Có ngày chung thì tính liền lạc được truyền lại, còn bước nhảy thì không.
:::

## Ghi chú lịch sử

**Lời hứa vừa đủ.** Với một chuỗi, các mô hình là tổng của những số hạng đầu, còn bản vẽ là tổng của cả chuỗi. Có ngày chung thì tổng của các hàm số liên tục là hàm số liên tục, nhưng như con chuột chũi cho thấy, đòi hỏi ấy hơi quá mức cần. Nhà toán học người Ý Cesare Arzelà muốn có một điều kiện không thừa cũng không thiếu. Năm 1883 ông tìm ra và gọi là "hội tụ đều từng bậc": một chuỗi hàm số liên tục có tổng liên tục khi và chỉ khi nó hội tụ theo kiểu yếu hơn này. Ulisse Dini, người mà định lý về các mô hình chỉ giảm mang tên, quê ở Pisa. Năm 1865 ông được học bổng sang Paris, và năm 1878 ông cho in cuốn sách về nền tảng của hàm số một biến thực.

*Nguồn: "Cesare Arzelà" và "Ulisse Dini", MacTutor History of Mathematics Archive.*
