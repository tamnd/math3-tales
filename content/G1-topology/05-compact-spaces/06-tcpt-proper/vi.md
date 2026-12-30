---
title: Những cỗ máy đưa sách về nhà
form: 2
quote: "Xin quý vị đứng thành một đường thẳng. À, quý vị vốn là đường thẳng rồi."
by: "Thông báo trên cửa thư viện, chín giờ rưỡi"
---

Bốn cỗ máy thì chỉ một cỗ lúc nào cũng đưa được sách về nhà, và tối đầu tiên chẳng ai đoán nổi là cỗ nào. Cả bốn đứng dưới hầm thư viện và làm cùng một việc. Trên đường thẳng vô tận, ở mỗi con số có một độc giả. Độc giả ở $x$ ném một cuốn sách vào máy, và máy đặt cuốn ấy lên kệ ở chỗ $f(x)$. Cái kệ cũng là một đường thẳng vô tận.

Cỗ thứ nhất bình phương, cỗ thứ hai nâng $2$ lên lũy thừa $x$, cỗ thứ ba đặt sách ở $\frac{1}{1+x^2}$, còn cỗ thứ tư, một cỗ máy có sở thích giản dị, đặt mọi cuốn sách vào chỗ số $5$. Cả bốn đều liên tục: ai ở gần nhau thì sách cũng nằm gần nhau.

Thỉnh thoảng ông Bernard lại muốn dọn trống một đoạn kệ. Ông viết một lệnh trả sách: ông nêu một đoạn compact, chẳng hạn từ $0$ đến $9$, và cuốn sách nào ở đó cũng phải về với chủ. Thế là Oliver phải ôm sách đi bấm chuông từng nhà. Với cỗ máy bình phương, chủ sách là những người từ $-3$ đến $3$, vì $3\cdot3=9$ và $(-3)\cdot(-3)=9$. Lại là một đoạn compact. Có vô số cánh cửa, nhưng con đường thì có hai đầu, và Oliver về kịp giờ uống trà.

![Hình 1. Cỗ máy bình phương. Đoạn kệ từ 0 đến 9 là của các độc giả từ -3 đến 3.](figs/01-vi.svg)

Với cỗ máy lũy thừa, ông Bernard ra lệnh trả đoạn từ $0$ đến $1$. Độc giả ở $0$ có sách trong đó, vì $2^0=1$. Độc giả ở $-1$ có một cuốn ở $\frac12$, độc giả ở $-2$ có một cuốn ở $\frac14$, độc giả ở $-10$ có một cuốn ở $\frac{1}{1024}$, và cứ thế không bao giờ hết. Oliver cầm danh sách đi về phía tây. Ngày thứ ba có bưu thiếp của cậu gửi về, từ quãng $-40\,000$, báo tin rằng dân ở đó ai cũng rất tốt bụng.

## Phải đến thăm những ai

Cỗ máy nào không thể gây ra cảnh ấy thì có một cái tên. **Một cỗ máy liên tục gọi là proper nếu với mỗi đoạn kệ compact, chủ của những cuốn sách trên đó cũng hợp thành một phần compact.** Vậy thì phải trả đoạn nào, Oliver cũng không phải đi mãi không dứt.

Trong tiếng Anh, "proper" nghe như gọn gàng ngăn nắp, và nghĩa ấy đánh lừa ta. Cỗ máy bình phương ném sách của $3$ và của $-3$ vào cùng một chỗ, vậy mà proper. Cỗ máy lũy thừa không bao giờ để hai cuốn chung một chỗ, vậy mà không proper. Một cỗ máy là proper vì đường đi tới các nhà chủ có chỗ kết thúc, chứ không phải vì cái kệ trông gọn mắt.

| Cỗ máy | Đoạn phải trả | Chủ của những cuốn sách | Kịp giờ trà? |
|---|---|---|---|
| $x^2$ | từ $0$ đến $9$ | từ $-3$ đến $3$ | có |
| $x^2$ | từ $1$ đến $4$ | từ $-2$ đến $-1$ và từ $1$ đến $2$ | có |
| $2^x$ | từ $0$ đến $1$ | tất cả từ $0$ về phía tây | không |
| $\frac{1}{1+x^2}$ | từ $0{,}1$ đến $1$ | từ $-3$ đến $3$ | có |
| luôn là $5$ | chỉ chỗ số $5$ | tất cả mọi người | không |

Dòng thứ tư cần một lời cảnh báo, và lời ấy đã làm ông Bernard mất một đêm. Ông thử cỗ máy thứ ba đúng bằng một lệnh này, từ $0{,}1$ đến $1$, rồi khen máy tốt. Sáng hôm sau ông ra lệnh trả đoạn từ $0$ đến $1$. Mọi cuốn sách của cỗ máy này đều nằm ở đó. Lần này Oliver không đi nữa, cậu dán một tờ thông báo lên cửa. Chín giờ rưỡi, cả đường thẳng vô tận đứng trước thư viện, không thiếu một ai, và mỗi người đòi một cuốn sách. Cũng như với các tấm thảm, **một lệnh êm đẹp chẳng chứng tỏ gì: câu hỏi đặt ra cho mọi đoạn compact.**

![Hình 2. Cỗ máy thứ ba. Lệnh trả đoạn từ 0,1 đến 1 thì chủ là các độc giả từ -3 đến 3, lệnh trả đoạn từ 0 đến 1 thì chủ là tất cả mọi người.](figs/02-vi.svg)

Thử từng chỗ riêng lẻ cũng chưa đủ. Với cỗ máy lũy thừa, mỗi chỗ có nhiều nhất một người chủ, và ghé một nhà thì nhanh thôi. Phải ra lệnh trả cả đoạn từ $0$ đến $1$ mới lộ ra chỗ hỏng.

::: {.verse}
**Danh sách của Oliver**

| Âm ba đi tới số ba,
| Xong là về kịp chén trà còn ngon.
| Hôm nay một quãng cỏn con,
| Từ không tới một, lon ton lên đường.
| Sang tây đã mấy dặm trường,
| Hết phường này lại một phường khác thưa.
| Phần trà xin hãy cứ chừa,
| Ngày về chắc phải nắng mưa mấy mùa.
:::

## Nút thắt về với nút thắt

Chuyện này thì liên quan gì đến nút thắt? Hãy cho mỗi đường thẳng, đường có độc giả và đường có sách, một nút thắt $\infty$. Rồi cho một độc giả dọn nhà đi xa, xa mãi, về phía đông hoặc phía tây. Sách của người ấy đi về đâu?

| Độc giả | $x^2$ | $2^x$ | $\frac{1}{1+x^2}$ |
|---:|---:|---:|---:|
| $-100$ | $10000$ | nhỏ hơn $10^{-30}$ | khoảng $0{,}0001$ |
| $-10$ | $100$ | khoảng $0{,}001$ | khoảng $0{,}01$ |
| $0$ | $0$ | $1$ | $1$ |
| $10$ | $100$ | $1024$ | khoảng $0{,}01$ |
| $100$ | $10000$ | lớn hơn $10^{30}$ | khoảng $0{,}0001$ |

Với cỗ máy bình phương, ai đi xa thì sách cũng đi xa. Với cỗ máy lũy thừa, điều ấy chỉ đúng ở phía đông. Độc giả ở tít phía tây lại có sách nằm sát chỗ số $0$, ngay giữa kệ. Cỗ thứ ba thì kéo sách từ cả hai phía về $0$.

Bây giờ ta cho máy gửi cả nút thắt đến nút thắt. Nếu khi ấy máy vẫn liên tục thì ta nói máy **tôn trọng nút thắt**. Liên tục nghĩa là tấm thảm nào của kệ sách, đem đi ngược qua máy, cũng thành một tấm thảm bên phía độc giả. Với các tấm thảm cũ thì điều ấy đã có sẵn, chỉ những tấm phủ nút thắt là mới. Một tấm như thế chỉ để hở một phần compact $K$ của kệ. Đem tấm ấy đi ngược thì phần để hở là những người có sách trong $K$. Muốn phần còn lại là thảm phủ nút thắt bên phía độc giả, những người chủ ấy phải hợp thành một phần compact, và chỉ cần thế. Vậy hai câu hỏi là một. **Một cỗ máy giữa hai đường thẳng như thế là proper khi và chỉ khi máy tôn trọng nút thắt.** Cái gì chạy trốn ở bên này thì cũng phải chạy trốn ở bên kia.

![Hình 3. Khi đã buộc nút thắt, cỗ máy bình phương gửi cả tít phía tây lẫn tít phía đông tới cùng những chỗ ở gần nút thắt. Cỗ máy lũy thừa gửi tít phía tây về chỗ số 0.](figs/03-vi.svg)

## Không mất chỗ nào ở mép

Cỗ máy proper thì được ích gì? Món quà đầu tiên dành cho các tập đóng. Tất cả độc giả gộp lại là một tập đóng, vì cả đường thẳng lúc nào cũng đóng. Với cỗ máy lũy thừa, sách của họ nằm ở mọi chỗ trên $0$. Riêng chỗ số $0$ thì trống, dù có những cuốn sách nằm gần đó bao nhiêu cũng được. Vậy là một tập đóng các độc giả lại có một tập sách không đóng. Cái chỗ ở mép đã rơi mất.

Cỗ máy proper thì không đánh rơi gì: **độc giả hợp thành tập đóng thì chỗ sách của họ cũng hợp thành tập đóng.** Hãy thử với cỗ máy bình phương và mọi độc giả từ $2$ về phía đông. Sách của họ bắt đầu từ chỗ $4$, nên ở chỗ $3$ không có cuốn nào của họ. Ta tìm một tấm thảm phủ lên $3$ mà không chạm tới những cuốn sách ấy. Chỗ $3$ có hành lý xách tay, như trong chuyện dải ruy băng: khoảng mở giữa $1$ và $9$ nằm trong đoạn compact từ $1$ đến $9$. Ai có sách trong đoạn compact này? Chỉ những người thuộc một phần compact, vì máy proper. Các độc giả của ta trong số đó, ở đây là từ $2$ đến $3$, là một phần đóng của phần ấy, nên cũng hợp thành một tập compact. Qua máy, họ cho một tập compact các chỗ, ở đây là từ $4$ đến $9$, và trong thế giới Hausdorff thì tập ấy đóng.

Ta bỏ những chỗ ấy ra khỏi khoảng mở. Phần còn lại nằm giữa $1$ và $4$, và phần này mở: đó là phần chung của khoảng mở với tập mở ở ngoài những chỗ kia. Tấm thảm phủ lên $3$ đây rồi. Không bước nào cần đến các con số. Với cỗ máy proper nào, tập đóng độc giả nào và chỗ nào không có sách của họ thì cũng làm được như vậy, miễn là kệ sách là thế giới Hausdorff và chỗ nào cũng có hành lý xách tay.

![Hình 4. Cỗ máy lũy thừa đánh rơi chỗ số 0. Cỗ máy bình phương giữ được mép.](figs/04-vi.svg)

## Chỗ thấp nhất của một thung lũng

Món quà thứ hai dành cho những ai đi tìm cái thấp nhất, rẻ nhất hay ngắn nhất. Có chắc là có một cái như thế không? Trong thế giới của cỗ máy lũy thừa, các con số tụt từ $1$ xuống $\frac12$, xuống $\frac14$ rồi xuống mãi, số nào cũng còn trên $0$, và chẳng số nào thấp nhất.

Bây giờ cho độ cao của mặt đất ở chỗ $x$ là $x^2-6x+11$ mét. Ngôi nhà đứng ở chỗ số $0$, ở độ cao $11$ mét. Về cả hai phía, mặt đất rồi cũng lên cao hơn mọi độ cao. Ở xa thì đi xa, nên cỗ máy này proper. Những ai ở ngang hoặc thấp hơn ngôi nhà? Đó là chủ sách của đoạn từ $0$ đến $11$, nên họ hợp thành một phần compact. Ở đây là đoạn từ $0$ đến $6$. Trên một phần compact, máy liên tục có giá trị thấp nhất, cũng như sợi dây đủ hai đầu có một chỗ ấm nhất và một chỗ lạnh nhất. Còn ngoài đoạn ấy thì ai cũng ở cao hơn ngôi nhà. Vậy chỗ thấp nhất trong đoạn cũng là chỗ thấp nhất của tất cả. Đó là chỗ số $3$, ở độ cao $2$ mét.

Trong lý lẽ này, chẳng có gì là riêng của công thức kia. **Nếu một cỗ máy proper không bao giờ xuống dưới một con số cố định nào đó thì có một giá trị thấp nhất, và có chỗ đạt giá trị ấy.** Người ta biết được rằng có chỗ thấp nhất trước khi nhìn thấy chỗ ấy, và khi đó mới đáng công đi tìm.

![Hình 5. Mọi chỗ ngang hoặc thấp hơn ngôi nhà hợp thành đoạn từ 0 đến 6. Chỗ thấp nhất của tất cả phải nằm trong đó. Cỗ máy lũy thừa không có chỗ thấp nhất.](figs/05-vi.svg)

Hai cỗ máy proper nối đuôi nhau lại là một cỗ máy proper. Hỏi ngược qua máy sau được một phần compact, hỏi ngược tiếp qua máy trước lại được một phần compact. Trong mặt phẳng thì cũng như trên đường thẳng. Với cỗ máy $x^2+y^2$ và lệnh trả đoạn từ $0$ đến $9$, những người chủ hợp thành một hình tròn bán kính $3$ có cả viền. Cỗ máy đổ bóng thì quên độ cao: máy gửi điểm $(x;y)$ đến $x$, và người ta viết $(x;y)\mapsto x$. Ở đây chỉ hỏi một chỗ thôi đã nhận về cả một cột vô tận.

| Cỗ máy | Proper? | Lý do trong một dòng |
|---|---|---|
| $x^2$ và $x^2-6x+11$ | có | cái ở xa được gửi đi xa |
| $2^x$ | không | phía tây bị kéo về $0$ |
| $x^2+y^2$ trên mặt phẳng | có | những người chủ hợp thành hình tròn có viền |
| Đổ bóng $(x;y)\mapsto x$ | không | một chỗ có cả một cột vô tận |
| Mọi cỗ máy liên tục từ một thế giới compact đến một thế giới Hausdorff | có | chủ của một phần đóng là một phần đóng của thế giới compact |

![Hình 6. Trong mặt phẳng: những người chủ hợp thành một hình tròn, hoặc một cột không dứt.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ một lệnh trả sách đến chỗ thấp nhất.](figs/07-vi.svg)

::: {.verse}
**Máy bừa và máy ngăn nắp**

| Cỗ này xếp sách lung tung,
| Sách hai nhà lại xếp chung một dòng.
| Vậy mà có lệnh là xong,
| Đi thăm một chốc, trà trong còn đầy.
| Cỗ kia ngăn nắp xưa nay,
| Cuốn nào chỗ nấy, hàng ngay lối đều.
| Từ không tới một, bao nhiêu?
| Mòn chân mấy kiếp còn nhiều cửa xa.
:::

Đến ngày thứ tư thì Oliver về. Cậu kể đã gặp nút thắt ở ngoài ấy và hỏi thăm đường. Ông Bernard tắt ba cỗ máy, để cỗ thứ nhất chạy tiếp. Rồi ông đóng vali. Trong đó có một sợi dây đủ hai đầu, một chiếc vòng, một bức tường, một hình tròn có cả viền và một đường thẳng vô tận có nút thắt, và nắp vali đóng xuống mà không cần ai ngồi lên. Chỉ còn thừa lại vài tấm thảm và một mẩu dây. Có thể thử chuyện này trên bàn bếp được không nhỉ?

## Bí mật toán học

> **Proper.** Ánh xạ liên tục $f:X\to Y$ là proper nếu với mỗi tập compact $K$ trong $Y$, tập $f^{-1}(K)$ là compact.
>
> **Nút thắt.** Cho $X$ và $Y$ là các không gian Hausdorff compact địa phương, và $f:X\to Y$ liên tục. Khi đó $f$ là proper khi và chỉ khi ánh xạ $X^*\to Y^*$ trùng với $f$ trên $X$ và đưa $\infty$ đến $\infty$ là liên tục.
>
> **Đóng.** Ánh xạ proper vào một không gian Hausdorff compact địa phương đưa tập đóng thành tập đóng.
>
> **Giá trị thấp nhất.** Nếu $X$ khác rỗng và $a$ là một số thì hàm proper $f:X\to[a,\infty)$ có giá trị nhỏ nhất.

Ở đây $f^{-1}(K)$ là tập mọi $x$ có $f(x)$ thuộc $K$, tức là tập những người chủ. Ký hiệu $[a,\infty)$ chỉ mọi số từ $a$ trở lên. Còn $X^*$ là $X$ thêm nút thắt.

## Sổ tay của Alice

| Ý | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $f^{-1}(K)$ | Chủ của những cuốn sách trên một đoạn kệ | Hỏi ngược một cỗ máy |
| Proper | Oliver lúc nào cũng về kịp giờ trà | Đưa cả thứ xếp được đi ngược trở lại |
| Mọi đoạn compact | Hàng người lúc chín giờ rưỡi | Đừng tin vào một lệnh êm đẹp |
| Nút thắt | Ở xa thì đi xa | Thử máy bằng cách nhìn về hai phía xa |
| Ánh xạ đóng | Không mất chỗ nào ở mép | Biết rằng giới hạn vẫn nằm trong ảnh |
| Giá trị thấp nhất | Thung lũng bên dưới ngôi nhà | Biết rằng có một lời giải tốt nhất |

## Thử nghĩ xem

1. Với cỗ máy $x^3$, sách trên đoạn từ $0$ đến $8$ là của những độc giả nào? Máy này có proper không?
2. Cỗ máy $x^3-x$ đặt ba cuốn sách vào chỗ số $0$. Sách của ai? Đó có phải dấu hiệu máy không proper không?
3. Một cỗ máy đặt sách của $x$ ở chỗ $x+\frac{1}{x}$, nhưng chỉ độc giả ở trên $0$ tham gia. Trên kệ có chỗ thấp nhất nào có sách không? Chỗ nào?

::: {.answers}
**Lời giải.** 1. Các độc giả từ $0$ đến $2$. Máy này proper, vì tít phía đông được gửi đến tít phía đông, tít phía tây được gửi đến tít phía tây. 2. Sách của $-1$, của $0$ và của $1$. Không phải, vì ba người là một tập compact, và ở đây cái ở xa cũng được gửi đi xa. 3. Có. Ở gần $0$ thì phần $\frac1x$ lớn lên, còn ở tít phía đông thì phần $x$ lớn lên. Vậy trả đoạn compact nào thì những người chủ cũng hợp thành một phần compact, và có giá trị thấp nhất. Đó là $2$, của độc giả ở $1$.
:::

## Ghi chú lịch sử

**Giá trị thấp nhất mà chưa ai kiểm tra.** Trong luận án năm 1851, Riemann dùng một phương pháp đi tìm hàm số làm cho một đại lượng nào đó nhỏ nhất. Ông học được phương pháp ấy trong các bài giảng của Dirichlet và đặt theo tên thầy. Weierstrass chỉ ra rằng chẳng có gì bảo đảm giá trị nhỏ nhất ấy tồn tại. Nhiều người bèn nghi ngờ các phương pháp của Riemann. Weierstrass thì vẫn tin vào kết quả của Riemann và nhờ học trò là Schwarz tìm những chứng minh khác. Năm 1901, Hilbert sửa được phương pháp này.

*Nguồn: J J O'Connor và E F Robertson, "Georg Friedrich Bernhard Riemann" và "Karl Theodor Wilhelm Weierstrass", MacTutor History of Mathematics Archive.*
