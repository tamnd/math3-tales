---
title: Đo mặt hồ bằng mưa
form: 2
quote: "Tớ đã đo cái hồ mà không bị ướt. Sàn đò thì không được may như thế."
by: "Oliver, trong sổ nhật ký của con đò"
---

Trong sổ của phòng quản lý cảng có một hàng để trống đã sáu mươi năm. Hàng ấy ghi: "Hồ trong sân. Hình dạng: tròn. Diện tích, phải đo chứ không được tính: ______ mét vuông." Chẳng ai muốn cầm thước dây lội xuống nước.

Đêm ấy đò buộc ở bến cảng, và cái sân nằm ngay bên cạnh, sau một bức tường thấp. Đó là một hình vuông lát đá, dài hai mươi mét, rộng hai mươi mét, còn cái hồ bên trong thì chạm cả bốn cạnh. Khi mưa bắt đầu rơi, người ta nghe được từng giọt. Rơi xuống đá thì kêu tách. Rơi xuống nước thì kêu tõm.

![Hình 1. Cái sân nhìn từ trên xuống, với 300 giọt mưa do máy tính thả với số khởi đầu cố định. Có 228 giọt màu xanh rơi xuống hồ.](figs/01-vi.svg)

## Đếm tiếng tõm

Tối hôm trước cô bé Alice đã hỏi liệu có nghe ra được hồ rộng bao nhiêu không. Bây giờ cô nói lại như sau. Sân rộng $20\cdot20=400$ mét vuông. Nếu giọt mưa rơi xuống mọi chỗ trong sân với khả năng như nhau, thì xác suất rơi xuống hồ đúng bằng phần mà hồ chiếm trong sân:

$$p=\frac{\text{diện tích hồ}}{400}$$

Viết $1$ cho tiếng tõm và $0$ cho tiếng tách. Nếu các giọt độc lập với nhau thì đây là một đồng xu ra ngửa với xác suất $p$, và đồng xu đã hứa gì với cô thư ký thì mưa cũng hứa được như thế. Tỉ lệ tiếng tõm lặng dần về $p$. Lấy tỉ lệ ấy nhân với 400, ta được một số lặng dần về diện tích hồ.

Cậu bé Oliver đếm tiếng tõm, ông Arthur đếm tiếng tách, cho tới khi cả hai ngủ mất. Những con số dưới đây là do máy tính thả mưa bằng các số ngẫu nhiên:

| Số giọt | 400 × tỉ lệ tiếng tõm | Lệch dưới (20 lần trượt nhiều nhất 1) |
|---:|---:|---:|
| 100 | 308,0 | 54,3 |
| 1000 | 315,6 | 17,2 |
| 10 000 | 314,5 | 5,4 |
| 100 000 | 314,03 | 1,7 |
| 1 000 000 | 314,18 | 0,54 |

Cột cuối là lời hứa của Hoeffding ở truyện 10.3, đọc theo chiều ngược lại: với $n$ giọt và hai mươi lần chỉ được trượt một, tỉ lệ lệch chưa tới $\sqrt{\frac{\ln40}{2n}}$, rồi nhân số ấy với 400.

Hồ hình tròn, nên giáo sư Abel kiểm tra được đáp số. Bán kính là mười mét, nên diện tích là $\pi\cdot10\cdot10$, khoảng $314{,}16$ mét vuông. Mưa chưa từng nghe nói đến số $\pi$. Vậy mà mưa vẫn tìm ra các chữ số của nó, vì tỉ lệ tiếng tõm nhân với 4 thì lặng dần về $\pi$.

::: {.verse}
**Tách và tõm**

| Mưa rơi xuống sân đá,
| Mưa rơi xuống mặt hồ.
| Chỗ nào mưa cũng ghé,
| Đều như rây bột khô.
|
| Giọt thì tách trên đá,
| Giọt thì tõm, rồi im.
| Đếm từng tiếng một thôi
| Mà ra số cần tìm.
|
| Số ba rồi số một,
| Số bốn mất nửa đêm.
| Ông bảo: "Thêm số nữa,
| Chờ tóc bạc trắng thêm."
:::

## Mưa nhiều gấp trăm

Hãy nhìn lại cột cuối của bảng. Cứ xuống một hàng thì mưa nhiều gấp mười, mà lời hứa chỉ tốt lên chừng ba lần. Muốn thêm một chữ số thập phân thì phải có mưa nhiều gấp trăm. Đó là cái giá cũ của truyện 10.2, và mưa cũng không bớt cho ai.

![Hình 2. Ba trận mưa xuống cùng một cái hồ. Dải màu là lời hứa trong bảng. Trên trục ngang, mỗi vạch có số giọt gấp mười lần vạch trước.](figs/02-vi.svg)

Nếu mỗi giây đếm được một giọt thì mười nghìn giọt mất chưa tới ba giờ, và đáp số lệch chưa tới $5{,}4$ mét vuông, trừ ra nhiều nhất một trong hai mươi trận mưa như thế. Muốn diện tích chỉ còn lệch chừng $0{,}17$ mét vuông thì cần mười triệu giọt, tức 116 ngày. Với một cái hồ tròn, làm thế thật là dại. Lấy thước dây đo bán kính thì chỉ một phút là xong, mà còn tốt hơn.

Vậy cách này để làm gì? Để dùng cho những cái hồ có hình dạng khác. Mưa không cần công thức của đường bờ. Chỉ cần có người nói được với từng giọt: ở trong hay ở ngoài.

## Đo chiều cao thay vì đếm tiếng tõm

Cạnh hồ, gió đã dồn thành một đụn cát nhỏ giữa hai cây cọc cách nhau hai mét. Ở chỗ cách cọc thứ nhất $x$ mét, đụn cát cao $e^{-x^2}$ mét. Tức là cao $1$ mét ở cọc thứ nhất và chừng $2$ xăngtimét ở cọc thứ hai. Mặt bên của đụn cát, tức là phần nằm giữa đường ấy và mặt đất, có diện tích bao nhiêu?

Đó là diện tích dưới một đường cong, tức là một tích phân, và tích phân này nổi tiếng bướng bỉnh: không công thức nào ghép từ các hàm quen thuộc cho ra được nó. Có thể đặt quanh đụn cát một cái khung dài hai mét, cao một mét, rồi đếm những giọt rơi dưới đường cong. Nhưng một giọt chỉ biết nói "ở trong" hay "ở ngoài" thì đã bỏ phí mất một điều. Alice dùng nó khéo hơn. Hãy chọn ngẫu nhiên một chỗ $x$ giữa hai cọc rồi đo **chiều cao** tại đó. Trung bình của mọi chiều cao, nhân với chiều dài, chính là diện tích. Mặt bên của đụn cát rộng đúng bằng một hình chữ nhật có cùng chiều dài và cao bằng chiều cao trung bình.

![Hình 3. Mười hai chỗ chọn ngẫu nhiên và chiều cao tại đó. Hình chữ nhật nét đứt cao bằng trung bình cộng của mười hai chiều cao.](figs/03-vi.svg)

| Số chỗ đo | Trung bình chiều cao nhân 2 |
|---:|---:|
| 10 | 0,8999 |
| 100 | 1,0039 |
| 1000 | 0,8987 |
| 10 000 | 0,8880 |
| 100 000 | 0,8855 |

Giá trị đúng bắt đầu bằng $0{,}8821$. (Giáo sư Abel tìm ra nó bằng một trăm dải mỏng, theo cách ở dưới.) Luật mạnh nói rằng trung bình chiều cao lặng dần về đó, vì các chiều cao độc lập với nhau và có kỳ vọng. Luật không nói rằng hàng nào cũng tốt hơn hàng trên, và hàng thứ hai quả thật kém hàng thứ nhất.

Đo có hơn đếm không? Cả hai cách đều nhắm vào đúng con số cần tìm. Nhưng tiếng tõm được ghi là $0$ hoặc $1$, hai giá trị xa nhau hết mức, còn phần lớn chiều cao thì nằm đâu đó ở giữa. Phương sai của một chiều cao chưa bằng một nửa phương sai của một tiếng tõm: $0{,}119$ so với $0{,}247$. Vậy để có cùng độ lệch thường gặp, cách đo cần chưa tới một nửa số giọt.

![Hình 4. Mỗi cách được dùng 400 lần, mỗi lần 1000 giọt. Phía trên là kết quả của cách đếm. Phía dưới là kết quả của cách đo, nằm sát nhau hơn.](figs/04-vi.svg)

Đây là **phương pháp Monte Carlo**: viết con số cần tìm thành một kỳ vọng, để ngẫu nhiên chọn các trường hợp, rồi lấy trung bình cộng.

## Khi nào lưới tốt hơn, khi nào không

Giáo sư Abel cắt chính đụn cát ấy thành mười dải rộng bằng nhau, nối các đỉnh bằng đoạn thẳng rồi cộng các dải lại. Ông được $0{,}8818$. Mười dải đã thắng một trăm nghìn giọt mưa.

Dọc theo một đường, lưới chia đều tốt hơn mưa rất nhiều nếu đường cong trơn. Nhưng không phải trường hợp nào cũng chỉ là một chỗ trên một đường. Một chỗ trên đụn cát là một con số. Một chỗ trong sân là hai con số: cách bức tường này bao xa, cách bức tường kia bao xa. Ta nói trường hợp ấy có hai **chiều**. Cô thư ký thì muốn biết một giá trị trung bình tính trên mọi cách mà mười hành khách có thể đứng dọc lan can. Mỗi hành khách góp vào một con số, nên mỗi trường hợp có mười chiều. Lưới có mười vạch theo mỗi chiều thì cứ thêm một chiều là số điểm lại gấp mười:

| Số chiều | Số điểm của lưới, mỗi chiều mười vạch | Số giọt để lệch dưới 0,01 (20 lần trượt nhiều nhất 1) |
|---:|---:|---:|
| 1 | 10 | 18 445 |
| 2 | 100 | 18 445 |
| 3 | 1000 | 18 445 |
| 10 | 10 000 000 000 | 18 445 |

Cột cuối lại là con số của cô thư ký. Nó đúng cho trung bình của mọi giá trị nằm giữa $0$ và $1$, và không hỏi mỗi trường hợp có bao nhiêu chiều. Trong lời hứa của Hoeffding chỉ có số trường hợp và các cận. Lưới cũng có sai số, và bảng này không cho thấy điều đó: nó tùy vào chiều cao thay đổi êm hay gắt. Nhưng với mười chiều, ngay cái lưới thưa như thế cũng cần mười tỉ điểm, còn mưa chỉ cần 18 445 giọt.

![Hình 5. Mười vạch trên một đường và một trăm vạch trong một hình vuông. Bên cạnh là mười giọt và một trăm giọt. Lưới phải lớn lên theo mỗi chiều. Các giọt thì chỉ cần độc lập.](figs/05-vi.svg)

## Khi mưa nói dối

Sang giờ thứ hai, Oliver thấy có quá nhiều tiếng tách. Máng nước của phòng quản lý cảng bị dột. Cứ mười giọt thì một giọt không từ trời mà từ máng nước rơi xuống, và lúc nào cũng rơi trên đá, dọc chân tường.

Khi ấy luật số lớn ra sao? Luật vẫn giữ lời. Tỉ lệ tiếng tõm lặng dần, và dải quanh nó hẹp lại. Nhưng xác suất nghe tiếng tõm bây giờ chỉ bằng $\frac9{10}$ lúc trước, nên tỉ lệ nhân với 400 lặng dần về $0{,}9\cdot314{,}16\approx282{,}7$. Một triệu giọt cho ra $282{,}7$ mét vuông. Diện tích hồ thì vẫn là $314{,}16$.

![Hình 6. Mưa đều và mưa có máng nước dột. Cả hai đều lặng dần. Mưa thêm nữa cũng không chữa được đường bên dưới.](figs/06-vi.svg)

Dải số cho biết phần sai do may rủi còn bao nhiêu. Nó không cho biết gì về một trận mưa rơi không đều, cũng không cho biết gì về những giọt không độc lập. Điều đó phải biết từ nơi khác, trước khi đếm.

Dải số còn cần biết trước các cận của chiều cao. Nếu ở gần một chỗ nào đó đường cong vọt lên mãi không ngừng thì chiều cao vẫn có thể có kỳ vọng, và khi ấy trung bình cộng vẫn lặng dần về đó. Nhưng một giọt hiếm hoi rơi gần chỗ ấy cũng đủ hất trung bình cộng đi xa, và không vẽ được dải nào theo kiểu Hoeffding.

## Con đường đã đi

![Hình 7. Từ con số cần tìm đến một con số có kèm dải. Phía trên ghi điều các giọt phải có, phía dưới ghi điều dải sai số cần đến.](figs/07-vi.svg)

::: {.verse}
**Đo bằng mưa**

| Số cần tìm, hãy coi là
| Trung bình của thứ đo qua nhiều lần.
| Mưa rơi đều khắp xa gần,
| Đo xong hãy viết kèm phần lệch đi.
| Thêm chiều chẳng tốn thêm gì,
| Thêm con số lẻ, mưa thì gấp trăm.
| Máng kia dột xuống âm thầm,
| Mưa thêm, số vẫn cứ nhầm y nguyên.
:::

Buổi sáng, với mười nghìn giọt mưa đã đếm, cô thư ký điền vào hàng trống: "314, hơn kém 6 mét vuông, đo bằng mưa." Rồi cô hỏi đường bờ của cả vịnh trông ra sao. Cô không cần diện tích. Cô cần chính đường ấy.

Ông Arthur xoay đồng xu trong tay. Một đường thì ở chỗ nào cũng có một chiều cao, còn một đồng xu chỉ có hai mặt. "Cô cho tôi vẽ nó bằng cách tung đồng xu nhé?" ông hỏi.

## Bí mật toán học

> **Phương pháp Monte Carlo.** Cho $U_1,U_2,\dots$ độc lập và phân phối đều trên $[a;b]$, và $g$ là một hàm số có tích phân hữu hạn. Khi đó hầu chắc chắn
>
> $$\frac{b-a}n\sum_{i=1}^n g(U_i)\longrightarrow\int_a^b g(x)\,dx .$$
>
> **Dải sai số.** Nếu $m\le g(x)\le M$ với mọi $x$, thì với số $n$ định trước, vế trái lệch chưa tới
>
> $$(b-a)(M-m)\sqrt{\frac{\ln(2/\delta)}{2n}}$$
>
> với xác suất ít nhất $1-\delta$.

Cách đọc các ký hiệu: "phân phối đều trên $[a;b]$" nghĩa là mọi chỗ giữa $a$ và $b$ đều có khả năng như nhau. Tích phân $\int_a^b g(x)\,dx$ là diện tích dưới đường $g$ từ $a$ đến $b$, trong đó phần nằm dưới trục được tính là âm. $\delta$, đenta, là xác suất sai mà ta cho phép; trong truyện là $\frac1{20}$. Hai số $m$ và $M$ là cận của chiều cao.

Vì sao điều này đúng? Với một chỗ $U$, kỳ vọng của $g(U)$, tức là trung bình lý thuyết, bằng $\frac1{b-a}\int_a^b g(x)\,dx$, đúng bằng chiều cao trung bình. Phần còn lại là việc của luật mạnh, và dải sai số là bất đẳng thức Hoeffding ở truyện 10.3. Với cái hồ, ta chọn chỗ trong hình vuông và lấy $g=1$ trên nước, $g=0$ trên đá.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Xác suất là một diện tích | Tiếng tách và tiếng tõm | Đo những hình không có công thức |
| Chiều cao trung bình nhân chiều dài | Đụn cát và hình chữ nhật | Tìm diện tích dưới đường cong |
| Đo thay vì đếm | Hai đống kết quả, một đống hẹp hơn | Cùng độ lệch mà bớt một nửa công |
| Mưa nhiều gấp trăm | Thêm một chữ số thập phân | Biết cái giá phải trả |
| Bao nhiêu chiều cũng được | Lưới lớn lên, mưa thì không | Bài toán có nhiều ẩn số |
| Máng nước dột | Dải hẹp quanh một con số sai | Kiểm tra nguồn trước khi đếm |

## Thử nghĩ xem

1. Trong một cái sân 100 mét vuông, 250 trên 1000 giọt mưa rơi xuống luống hoa. Bạn ước lượng luống hoa rộng bao nhiêu? Con số ấy có thể lệch đến đâu, nếu hai mươi lần chỉ được trượt một? (Trong bảng, với 1000 giọt và 400 mét vuông, số ấy là $17{,}2$.)
2. Tìm diện tích đụn cát thế nào nếu cái khung dài hai mét và cao *hai* mét? Lấy khung rộng hơn mức cần thiết có phải là ý hay không?
3. Một máy tính lấy các giọt mưa từ một dãy số ngẫu nhiên, và cứ sau 1000 số thì dãy lặp lại từ đầu. Máy thả một triệu giọt. Đáp số tốt đến đâu?

::: {.answers}
**Lời giải.** 1. Khoảng 25 mét vuông. Dải sai số bằng một phần tư của trường hợp 400 mét vuông, tức khoảng $4{,}3$. 2. Đếm tỉ lệ giọt rơi dưới đường cong rồi nhân với diện tích khung là $4$. Về lâu về dài vẫn đúng, nhưng ít giọt trúng hơn, tỉ lệ lại nhân với số lớn hơn, nên kết quả lệch nhiều hơn. 3. Chỉ tốt bằng một vòng của dãy số. Các giọt về sau là bản chép chứ không phải những trường hợp độc lập, và một triệu giọt ấy không biết gì hơn vòng đầu tiên.
:::

## Ghi chú lịch sử

**Một ván bài kiên nhẫn.** Năm 1946, nhà toán học Stanisław Ulam đang dưỡng bệnh và chơi bài một mình. Ông tự hỏi xác suất để ván bài Canfield với 52 lá đi được đến cùng là bao nhiêu. Tính toán mãi, ông nghĩ có lẽ thực tế hơn là xếp bài một trăm lần rồi đếm số ván thành công. Sau đó ông nghĩ tới những bài toán vật lý, kể ý ấy cho John von Neumann, và hai người bắt đầu lên kế hoạch tính toán trên những máy tính điện tử đầu tiên. Năm 1949, Nicholas Metropolis và Ulam công bố một bài báo mang tên "The Monte Carlo method".

*Nguồn: R. Eckhardt, "Stan Ulam, John von Neumann, and the Monte Carlo Method", Los Alamos Science, số đặc biệt 1987; N. Metropolis và S. Ulam, Journal of the American Statistical Association 44 (1949).*

**Chiếc kim trên sàn nhà.** Cũng có thể tìm số $\pi$ bằng một chiếc kim. Năm 1777, Georges-Louis Leclerc, bá tước Buffon, mô tả một thí nghiệm trên sàn ghép bằng những tấm ván song song. Người ta ném chiếc kim xuống nhiều lần rồi đếm xem bao nhiêu lần kim nằm vắt qua khe ván. Nếu kim dài bằng bề rộng tấm ván thì xác suất ấy là $\frac2\pi$. Trong một bài báo năm 1980, tác giả kể rằng 2000 lần ném cho ông $3{,}1430$. Với số lần ném ít như thế, thường không thể mong gần được đến vậy.

*Nguồn: MacTutor History of Mathematics, "Georges Louis Leclerc Comte de Buffon".*
