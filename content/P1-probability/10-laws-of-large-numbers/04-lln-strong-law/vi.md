---
title: Một lần cho mãi mãi
form: 2
quote: "Đêm ấy không có hồi kết. Thật dễ chịu, vì tôi chưa hề có kế hoạch gì cho buổi sáng."
by: "Ông Arthur, bên bánh lái"
---

Cô thư ký đã về nhà, nhưng câu hỏi cuối cùng chưa ai trả lời thì còn ở lại trên đò. Giáo sư Abel gỡ chiếc chuông nhỏ ở cửa khoang, đem treo phía trên bánh lái.

"Ta cần một đêm không bao giờ hết," ông nói. "Ông Arthur cứ tung rồi qua vịnh, tung rồi qua vịnh, và không ai đánh cồng báo sáng. Sau mỗi chuyến ta xem tỉ lệ ngửa. Nếu nó lệch khỏi một nửa từ một phần mười trở lên thì chuông kêu."

Họ chờ tiếng chuông cuối cùng. Chỉ chưa biết có tiếng ấy hay không.

## Chiếc chuông

Nhờ có số bến, quy tắc này tính rất nhanh. Sau $n$ chuyến đò ở bến $D$, tức là số lần ngửa trừ số lần sấp. Tỉ lệ ngửa bằng $\frac12+\frac D{2n}$, nên nó lệch từ một phần mười trở lên khi $D$ hoặc $-D$ ít nhất bằng $\frac n5$. Sau mười chuyến, lệch hai bến là chuông đã kêu. Sau một nghìn chuyến thì phải lệch hai trăm bến.

Họ thử chiếc chuông với cuốn sổ nhật ký cũ. Chuông kêu sau các chuyến 1, 3, 4, 5, 8 và 20.

![Hình 1. Đoạn đầu cuốn sổ. Chuông kêu khi tỉ lệ nằm trên mép dải hoặc ở ngoài dải.](figs/01-vi.svg)

Từ đó đến hết mười nghìn hàng, chuông không kêu lần nào nữa. Vậy tiếng chuông sau chuyến 20 có phải là tiếng cuối cùng không? Cuốn sổ không thể biết. Sổ nào cũng có hàng cuối, còn một đêm không có hồi kết thì không.

::: {.verse}
**Tiếng chuông**

| Đầu đêm chuông nôn nóng,
| Chuyến một, rồi chuyến ba,
| Bốn, năm đều lên tiếng,
| Rồi nghỉ để đò qua.
|
| Chuyến tám, chuyến hai mươi,
| Chuông còn kêu đôi lần.
| Từ đó cho hết sổ
| Không một tiếng nào ngân.
|
| "Có tiếng cuối cùng chăng?"
| "Hầu chắc chắn là có.
| Nhưng tiếng nào là cuối
| Thì chuông không nói rõ."
:::

## Cột không phải là hàng

Cậu bé Oliver nghĩ rằng chuyện này họ đã biết rồi, vì luật yếu nói rằng vào lúc thật muộn thì chuông hiếm khi kêu.

Luật yếu nói đúng như thế. Hãy lấy một chuyến thật muộn, chẳng hạn chuyến thứ một trăm, rồi xét mọi đêm có thể xảy ra. Ở chuyến ấy chuông kêu với xác suất $0{,}057$. Ở chuyến 1000, xác suất chỉ còn chừng 3 phần 10 tỉ. Đó là câu hỏi về một **cột**: một chuyến, mọi đêm.

Ông Arthur thì hỏi về một **hàng**: một đêm, mọi chuyến. Hai câu hỏi khác nhau, và chính Oliver đã thấy tận mắt. Trong truyện 10.1, ngọn đèn trên bờ tìm thấy thuyền của cậu mỗi lúc một thưa, vậy mà vòng nào nó cũng quay lại, mãi mãi. Trong một đêm vô tận, một xác suất nhỏ có vô số dịp để xảy ra.

![Hình 2. Mười hai đêm, mỗi đêm 200 chuyến, do máy tính tung với số khởi đầu cố định. Mỗi vạch là một tiếng chuông, và những vạch sát nhau trông như một khối. Luật yếu nhìn dọc một cột. Ông Arthur nhìn ngang một hàng.](figs/02-vi.svg)

Cũng máy tính ấy đã chơi 1000 đêm, mỗi đêm 2000 chuyến:

| Chuông còn kêu sau chuyến | trong bao nhiêu đêm, trên 1000 đêm |
|---:|---:|
| 10 | 894 |
| 50 | 280 |
| 100 | 77 |
| 200 | 10 |
| 300 | 2 |
| 500 | 0 |

Thoạt nhìn thì tưởng là có tiếng cuối cùng. Nhưng máy tính dừng ở chuyến 2000, còn đêm vô tận thì không dừng.

## Đếm tiếng chuông

Cô bé Alice đề nghị đếm số tiếng chuông của cả một đêm. Với mỗi chuyến, ta viết $1$ nếu chuông kêu và $0$ nếu không, rồi cộng lại. Trung bình của một số $1$ hoặc $0$ như thế chính là xác suất chuông kêu. Các trung bình thì cộng được với nhau, dù có độc lập hay không. Vậy số tiếng chuông trung bình trong một đêm bằng xác suất chuông kêu ở chuyến 1, cộng xác suất ở chuyến 2, cứ thế mãi không dừng.

Nếu tổng này là một số hữu hạn thì mọi chuyện đã xong. Giả sử những đêm mà chuông kêu mãi mãi gộp lại có xác suất lớn hơn $0$. Khi đó chỉ riêng chúng cũng đủ làm cho số tiếng chuông trung bình thành vô hạn, trái với tổng hữu hạn. Vậy chúng có xác suất $0$. Đây là quy tắc ở truyện 2.5: nếu tổng các xác suất hữu hạn thì hầu chắc chắn chỉ có hữu hạn biến cố xảy ra.

Tổng ấy có hữu hạn không? Lời hứa của Chebyshev cho khoảng cách $\frac1{10}$ là $\frac{25}n$. Nhưng tổng $1+\frac12+\frac13+\frac14+\dots$ vượt qua mọi số. Hai số $\frac13$ và $\frac14$ cộng lại đã hơn $\frac12$, bốn số tiếp theo hơn $\frac12$, tám số tiếp nữa cũng vậy.

| Số các số hạng | Tổng các $\frac1n$ | Tổng các $\frac1{n^2}$ |
|---:|---:|---:|
| 10 | 2,93 | 1,55 |
| 100 | 5,19 | 1,635 |
| 1000 | 7,49 | 1,644 |
| 10 000 | 9,79 | 1,645 |

Điều đó không có nghĩa là chuông kêu mãi. Chỉ là lời hứa của Chebyshev quá yếu, không đủ để loại trừ chuyện ấy.

![Hình 3. Hai trăm tổng riêng đầu tiên. Tổng phía trên leo mãi không ngừng. Tổng phía dưới không bao giờ vượt quá 2.](figs/03-vi.svg)

Một lời hứa có $n^2$ ở mẫu thì được. Thật vậy, $\frac14$ nhỏ hơn $1-\frac12$, $\frac19$ nhỏ hơn $\frac12-\frac13$, $\frac1{16}$ nhỏ hơn $\frac13-\frac14$, cứ thế tiếp tục. Cộng tất cả các hiệu ấy lại thì các phần ở giữa triệt tiêu hết, nên tổng của mọi $\frac1{n^2}$ nhỏ hơn $2$.

## Mười sáu tích

Lời hứa của Hoeffding ở truyện 10.3 đủ nhỏ để dùng ở đây. Nhưng lời hứa ấy ta mới tạm công nhận, còn lần này ta có thể tự tay làm lấy. Chebyshev dùng bình phương của độ lệch. Alice dùng lũy thừa bậc bốn.

Số của bến $D$ là tổng của $n$ bước, mỗi bước là $1$ hoặc $-1$ với xác suất bằng nhau. Nhân $D\cdot D\cdot D\cdot D$ ra thì được rất nhiều tích, mỗi tích gồm bốn bước. Tích nào có trung bình khác $0$? Gọi hai trong số các bước là $a$ và $b$, rồi xem hai tích.

| $a$ | $b$ | $a\cdot a\cdot a\cdot b$ | $a\cdot a\cdot b\cdot b$ |
|---:|---:|---:|---:|
| $1$ | $1$ | $1$ | $1$ |
| $1$ | $-1$ | $-1$ | $1$ |
| $-1$ | $1$ | $-1$ | $1$ |
| $-1$ | $-1$ | $1$ | $1$ |

Ở tích thứ nhất, $b$ chỉ đứng một lần. Nó làm cho tích dương và âm với xác suất như nhau, nên trung bình bằng $0$. Hễ có một bước chỉ đứng trong tích đúng một lần thì đều như vậy. Ở tích thứ hai, bước nào cũng đứng hai lần. Các dấu trừ triệt tiêu, và tích luôn bằng $1$. Cùng một bước đứng cả bốn lần thì tích cũng bằng $1$.

![Hình 4. Hai chuyến, với hai bước a và b. Trong 16 tích gồm bốn bước, 8 tích màu cam luôn bằng 1. Các tích còn lại có trung bình bằng 0.](figs/04-vi.svg)

Với hai chuyến, còn lại 8 tích, nên trung bình của $D\cdot D\cdot D\cdot D$ là $8$. Có thể thử lại: trong một nửa số trường hợp $D$ bằng $2$ hoặc $-2$, lũy thừa bậc bốn là $16$; nửa kia thì $D$ bằng $0$. Với $n$ chuyến, có $n$ tích gồm bốn bước giống nhau. Còn hai bước khác nhau, mỗi bước đứng hai lần, thì có sáu cách xếp: $aabb$, $abab$, $abba$, $baab$, $baba$, $bbaa$. Có $\frac{n(n-1)}2$ cặp bước, nên được $6\cdot\frac{n(n-1)}2=3n^2-3n$ tích. Vậy trung bình của $D^4$ bằng

$$n+3n^2-3n=3n^2-2n$$

và số này nhỏ hơn $3n^2$. Bây giờ lại dùng lời hứa giản dị nhất của Chương 4, cho số $D^4$ không bao giờ âm. Chuông kêu khi $D^4$ ít nhất bằng $\left(\frac n5\right)^4$, và xác suất của điều đó không vượt quá

$$\frac{3n^2}{\left(\frac n5\right)^4}=\frac{3\cdot625}{n^2}=\frac{1875}{n^2}$$

Giờ thì ở mẫu đã có $n^2$. Số tiếng chuông trung bình trong một đêm vô tận nhỏ hơn $1875\cdot2=3750$. Con số này rất dè dặt, vì trung bình chính xác chỉ chừng $26$. Nhưng nó hữu hạn, nên hầu chắc chắn có tiếng chuông cuối cùng.

## Mọi chiếc chuông

Oliver chê chiếc chuông một phần mười thô quá. Họ bèn treo thêm một chiếc nhạy hơn, lệch một phần trăm đã kêu. Con số $1875$ lớn lên rất nhiều, nhưng ở mẫu vẫn là $n^2$, và tổng vẫn hữu hạn. Một phần nghìn cũng thế, và thêm mỗi chữ số thập phân nữa cũng thế.

Chiếc chuông nào rồi cũng im hẳn, trừ những đêm gộp lại có xác suất $0$. Các chuông đánh số được: chuông thứ nhất, thứ hai, thứ ba. Gộp tất cả các ngoại lệ ấy lại thì sao? Xác suất $0$ nhỏ hơn mọi số dương. Vậy các ngoại lệ của chuông thứ nhất có xác suất dưới $\frac1{2000}$, của chuông thứ hai dưới $\frac1{4000}$, của chuông thứ ba dưới $\frac1{8000}$, cứ thế tiếp tục. Gộp lại chưa tới $\frac1{1000}$. Thay một phần nghìn bằng một phần triệu hay bằng số dương nào khác thì cũng làm được như vậy. Thế nên gộp tất cả lại, xác suất vẫn là $0$. Hầu chắc chắn mọi chiếc chuông đều im hẳn, mỗi chiếc vào một lúc riêng. Khi chuông một phần mười đã im, tỉ lệ ở lại trong phạm vi một phần mười quanh một nửa. Khi chiếc tiếp theo đã im, tỉ lệ ở lại trong phạm vi một phần trăm. Tỉ lệ tới gần hơn mọi khoảng cách, và ở lại đó.

Đây là **luật mạnh số lớn**: với xác suất $1$, tỉ lệ ngửa hội tụ tới $\frac12$.

![Hình 5. Năm đêm do máy tính tung, tới 10 000 chuyến. Trên trục ngang, mỗi vạch có số chuyến gấp mười lần vạch trước. Dải rộng màu xanh thuộc về chuông một phần mười, dải hẹp màu vàng thuộc về chuông một phần trăm.](figs/05-vi.svg)

Chứng minh này dùng được cho mọi dãy số độc lập, cùng phân phối, miễn là lũy thừa bậc bốn của chúng có trung bình hữu hạn. Andrey Kolmogorov đã chứng minh rằng chỉ cần bản thân các số có trung bình là đủ. Điều này ta tạm công nhận; mục 10.4 của Math3 Handbook nói kỹ hơn.

## Những đêm không lặng

Oliver kết luận rằng tỉ lệ thế nào cũng phải về một nửa. Hầu chắc chắn thì có, nhưng hầu chắc chắn không phải là chắc chắn. Không gì cấm đồng xu ra ngửa mãi, và khi đó tỉ lệ luôn bằng $1$. Cũng không gì cấm nó lặp ngửa, ngửa, sấp không ngừng, và khi đó tỉ lệ lặng dần về $\frac23$. Mỗi đêm như thế, nếu định trước, có xác suất $0$, vì chỉ riêng $n$ lần tung đầu tiên đã có xác suất $\frac1{2^n}$. Luật còn nói mạnh hơn: tất cả những đêm mà tỉ lệ không lặng dần về một nửa, gộp lại, có xác suất $0$.

Có một nơi nhìn thấy được những đêm ấy. Hãy viết một số giữa $0$ và $1$ bằng các chữ số nhị phân. Chữ số thứ nhất cho biết số ấy nằm ở nửa nào, chữ số thứ hai cho biết nó nằm ở nửa nào của nửa ấy, cứ thế tiếp tục. Nếu thả một điểm lên đoạn từ $0$ đến $1$, chỗ nào cũng có khả năng như nhau, thì mỗi chữ số mới là một lần tung cân đối và độc lập với các chữ số trước. Vậy mỗi số là một đêm vô tận gồm toàn chữ số 0 và chữ số 1. Với $\frac13$, đêm ấy bắt đầu như sau: số này nằm ở nửa trái, chữ số $0$; trong nửa ấy nó nằm ở phần bên phải, chữ số $1$; rồi lại trái, lại phải. Các chữ số là $0101\ldots$, lặp mãi.

![Hình 6. Ba số xem như ba đêm. Màu cam là chữ số 1.](figs/06-vi.svg)

Với số $\frac13$, tỉ lệ chữ số 1 lặng dần về một nửa, với $\frac14$ thì về $0$, còn với $\frac17$ thì về $\frac13$. Có vô số ngoại lệ như vậy. Thế mà với hầu hết mọi số, tỉ lệ chữ số 1 đều lặng dần về một nửa. Số $\pi$ có thuộc loại ấy không? Chưa ai chứng minh được.

## Điều chuông không báo

Luật này không hẹn ngày. Khi chuông đã im một giờ, không ai nói được tiếng vừa rồi có phải là tiếng cuối cùng hay không. Muộn chừng nào thì đủ, đó là câu hỏi của truyện 10.3.

Luật này cũng chỉ nói về một mô hình: các lần tung độc lập, lần nào cũng cùng một xác suất. Đồng xu của ông Arthur có đúng như thế không thì chẳng cuốn sổ nào chứng minh nổi, vì sổ nào cũng có hàng cuối.

## Con đường đã đi

![Hình 7. Từ tiếng chuông đến luật mạnh. Điều kiện độc lập ghi phía trên bước cần đến nó. Phía dưới ghi điều đưa ta từ một chiếc chuông đến mọi chiếc chuông: mọi khoảng cách.](figs/07-vi.svg)

::: {.verse}
**Một lần cho mãi mãi**

| Muộn thì hiếm tiếng chuông ngân,
| Nhưng còn hiếm vẫn có lần chuông rung.
| Đem từng xác suất cộng chung,
| Tổng mà hữu hạn thì chuông cũng ngừng.
| Một chia n, tổng không dừng,
| Chia bình phương, tổng có chừng mà thôi.
| Chuông không hẹn trước một lời,
| Chỉ cho hay sẽ có hồi lặng câm.
:::

Giáo sư Abel treo chuông trở lại cửa khoang. Trong khoảng lặng ấy họ nghe thấy một thứ âm thanh chẳng theo nhịp nào: một giọt nước rơi xuống sàn đò, một giọt nữa rơi xuống bên mạn. Giọt này kêu tách, giọt kia kêu tõm. Alice lắng nghe một lúc. "Nếu chỉ đếm những tiếng tõm," cô hỏi, "thì có biết được mặt nước rộng bao nhiêu không?"

## Bí mật toán học

> **Luật mạnh số lớn (Kolmogorov).** Cho $X_1,X_2,\dots$ độc lập, cùng phân phối, có kỳ vọng $\mu$ hữu hạn; gọi $\overline X_n$ là trung bình cộng của $n$ số đầu tiên. Khi đó
>
> $$\mathbb P\Bigl(\lim_{n\to\infty}\overline X_n=\mu\Bigr)=1 .$$
>
> **Phần ta đã chứng minh** là trường hợp đồng xu cân đối. Các bước ấy cũng dùng được khi trung bình lũy thừa bậc bốn của độ lệch, $K=\mathbb E[(X_1-\mu)^4]$, là hữu hạn. Khi đó, với mỗi $\varepsilon>0$
>
> $$\mathbb P\bigl(|\overline X_n-\mu|\ge\varepsilon\bigr)\le\frac{3K}{\varepsilon^4n^2},\qquad \sum_{n=1}^\infty\frac{3K}{\varepsilon^4n^2}<\infty ,$$
>
> và theo bổ đề Borel-Cantelli thứ nhất, hầu chắc chắn $|\overline X_n-\mu|\ge\varepsilon$ chỉ xảy ra với hữu hạn giá trị $n$.

Cách đọc các ký hiệu: $\lim_{n\to\infty}$ là giá trị mà các trung bình cộng lặng dần về, tức là giới hạn, còn $\sum_{n=1}^\infty$ là tổng theo mọi $n$ kể từ $1$. $\mathbb P(\ldots)=1$ đọc là "hầu chắc chắn". Các chữ Hy Lạp là $\mu$, đọc là muy, chỉ kỳ vọng, tức là trung bình lý thuyết của một trường hợp, và $\varepsilon$, epsilon, chỉ độ lệch làm chuông kêu.

Với một lần tung ghi là $1$ hoặc $0$, kết quả nào cũng cách trung bình $\frac12$, nên $K=\frac1{16}$. Với $\varepsilon=\frac1{10}$, cận trên là $\frac{3}{16}\cdot\frac{10\,000}{n^2}=\frac{1875}{n^2}$, đúng như trong truyện.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cột và hàng | Một chuyến của mọi đêm, mọi chuyến của một đêm | Phân biệt luật yếu với luật mạnh |
| Đếm tiếng chuông | Cộng các xác suất lại | Tổng hữu hạn: hầu chắc chắn có tiếng cuối cùng |
| $\frac1n$ và $\frac1{n^2}$ | Một tổng leo mãi, một tổng nhỏ hơn 2 | Hiểu vì sao cần lời hứa tốt hơn |
| Lũy thừa bậc bốn | 16 tích, còn lại 8 | Đưa $n^2$ xuống mẫu |
| Mỗi chữ số thập phân một chuông | Chiếc nào rồi cũng im | Đi từ "ở gần" đến "hội tụ" |
| Hầu chắc chắn | Cái đêm toàn mặt ngửa | Có thể xảy ra mà xác suất vẫn bằng 0 |

## Thử nghĩ xem

1. Có người hứa rằng chuông kêu ở chuyến $n$ với xác suất không quá $\frac{100}{n\sqrt n}$. Tổng của mọi $\frac1{n\sqrt n}$ là hữu hạn. Có hầu chắc chắn là sẽ có tiếng chuông cuối cùng không?
2. Ông Arthur tung đồng xu mãi mãi. Bao nhiêu lần ông gặp mười mặt ngửa liên tiếp: không lần nào, hữu hạn lần, hay vô số lần? Điều đó có làm hỏng luật mạnh không? (Hãy cắt đêm thành từng khối mười lần tung.)
3. Các chữ số nhị phân của $\frac15$ là $0011$, lặp lại mãi. Tỉ lệ chữ số 1 lặng dần về đâu? Còn với số có chữ số đầu là $1$, rồi hai chữ số 0, bốn chữ số 1, tám chữ số 0, mười sáu chữ số 1, cứ thế mãi thì sao?

::: {.answers}
**Lời giải.** 1. Có. Chỉ cần tổng hữu hạn, còn từng số hạng trông thế nào không quan trọng. 2. Hầu chắc chắn là vô số lần. Một khối toàn ngửa có xác suất $\frac1{1024}$, và chính luật mạnh cho biết tỉ lệ những khối ấy lặng dần về $\frac1{1024}$. Trong một đêm dài, mười mặt ngửa là phần quá mỏng, không lay được tỉ lệ. 3. Với $\frac15$ thì về một nửa. Với số thứ hai, tỉ lệ không bao giờ lặng. Sau mỗi khối dài toàn chữ số 1, nó ở trên $\frac12$, sau mỗi khối dài toàn chữ số 0, nó ở dưới: nó cứ đưa qua đưa lại giữa khoảng $\frac23$ và $\frac13$.
:::

## Ghi chú lịch sử

**Luật nằm trong các chữ số.** Luật mạnh được phát biểu lần đầu không phải cho đồng xu mà cho các số. Năm 1909, Émile Borel xét các chữ số nhị phân của một số giữa 0 và 1, và chứng minh rằng với hầu hết mọi số, tỉ lệ chữ số 1 tiến tới một nửa. Năm 1917, Francesco Cantelli đưa ra một điều kiện cho các biến ngẫu nhiên độc lập, và ông đã dùng lũy thừa bậc bốn như Alice trong truyện này. Tên gọi "luật mạnh số lớn" là do Aleksandr Khinchin đặt. Điều kiện chỉ cần có kỳ vọng, dành cho các biến cùng phân phối, là của Andrey Kolmogorov.

*Nguồn: Encyclopedia of Mathematics, "Strong law of large numbers".*

**Số chuẩn tắc.** Định lý của Borel còn nói nhiều hơn thế. Với hầu hết mọi số, mỗi chữ số và mỗi nhóm chữ số đều xuất hiện nhiều như khi tung ngẫu nhiên, trong hệ nhị phân, hệ thập phân và mọi hệ đếm khác. Những số như thế gọi là số chuẩn tắc. Khó mà chỉ ra được một số cụ thể. Số 0,123456789101112 và cứ thế, trong đó mọi số nguyên được viết nối nhau, là chuẩn tắc trong hệ thập phân, nhưng nó được dựng lên để làm việc ấy. Với $\pi$, các chữ số đã tính được trông giống những lần tung ngẫu nhiên. Chưa có chứng minh nào cho thấy $\pi$ là số chuẩn tắc.

*Nguồn: Wolfram MathWorld, "Normal Number".*
