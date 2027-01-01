---
title: Ai ngồi đến cuối cùng?
form: 2
quote: "Mỗi chúng tôi có bốn chân, vậy mà chưa ai chạy bao giờ."
by: "Mười chiếc ghế đẩu, sau giờ đóng cửa"
---

Oliver ngồi vào ghế số năm, vì ghế số năm vừa thắng. Trò chơi thì đơn giản. Bọn trẻ ngồi thành vòng, người cầm trịch đi quanh, cứ hai em thì một em phải ra, cho đến khi chỉ còn một em. Ván vừa rồi mười đứa trẻ chơi, Oliver đứng xem. Bây giờ cậu ngồi vào chỗ của cô bé ghế số năm, lúc này vẫn còn đang cúi chào khán giả. Nhưng đúng lúc chuông reo bắt đầu ván mới thì một cậu bé đứng dậy đi mua kem, thành ra chỉ còn chín đứa. Ghế số ba thắng. Oliver chuyển sang ghế số ba. Chuông reo, một cô bé đi mua kem, và với tám đứa trẻ thì ghế số một thắng. Cậu sang ghế số một, còn bảy đứa, ghế số bảy thắng. Cậu sang ghế số bảy, còn sáu đứa, ghế số năm thắng.

"Ai thua cũng được bắt tay!" có tiếng hô, và Oliver được bắt tay lần thứ tư. Trò này do đích thân ông Talbrisk cầm trịch. Ông đi quanh phía trong vòng ghế, nhấc mũ chào đứa này rồi vỗ vai đứa kế tiếp, và ai bị vỗ vai thì phải đứng lên.

*Các em nhỏ ngồi thành vòng tròn trên những chiếc ghế đánh số 1, 2, 3 và cứ thế. Ông chủ phố đi vòng quanh. Ông bỏ qua ghế 1, mời em ở ghế 2 ra ngoài, bỏ qua ghế 3, mời em ở ghế 4 ra, cứ thế tiếp tục. Đến cuối vòng ông không dừng mà đi tiếp theo đúng lối ấy, hết vòng này sang vòng khác, qua những em còn ngồi. Em cuối cùng được ở lại và được rung chuông. Phải ngồi vào ghế nào?*

![Hình 1. Mười chiếc ghế. Ông chủ phố bắt đầu từ ghế 1 và bỏ qua ghế ấy, ghế 2 là ghế đầu tiên bị bỏ trống.](figs/01-vi.svg)

Ở nhà, bạn chơi được với mười đồng xu xếp thành vòng, dưới mỗi đồng để một mẩu giấy ghi số. Đồng xu ở lại cuối cùng nằm trên số nào, đó là đáp án. Trước khi bắt đầu, bạn hãy chọn một số.

## Bốn ván thua

Oliver chọn chiếc ghế vừa thắng, như đa số mọi người vẫn làm. Alice đã ghi lại các ván của cậu.

| Số trẻ | Ghế Oliver chọn | Ghế thắng |
|---:|---:|---:|
| 10 | chưa chơi, đứng xem | 5 |
| 9 | 5 | 3 |
| 8 | 3 | 1 |
| 7 | 1 | 7 |
| 6 | 7 | 5 |

Trước mỗi hồi chuông lại có người bỏ đi mua kem. Ghế nào thắng là tùy số trẻ, mà lần nào Oliver cũng ngồi vào ghế thắng của ván trước, ván đông hơn một đứa.

Ở cột cuối có $5$, $3$, $1$, vậy phải chăng cứ bớt hai? Nếu thế thì tiếp theo phải là chiếc ghế số âm một, mà chẳng bác thợ mộc nào đóng ghế ấy. Con số lại nhảy vọt lên $7$, rồi từ đó mới tiếp tục giảm hai.

::: {.verse}
**Chiếc ghế ván trước**

| Ván rồi ghế ấy thắng to,
| Cậu vào ngồi đó, khỏi lo nghĩ gì.
| Có em bỏ dở, ra đi
| Mua que kem lạnh, ghế thì đổi ngay.
| Cậu sang ghế mới thắng đây,
| Lại thêm em nữa vẫy tay ra ngoài.
| Thuộc từng chiếc ghế không sai,
| Mà quên đếm lại mấy ai đang ngồi.
:::

## Cái bảng cứ bắt đầu lại

Giáo sư Abel lấy một nắm xu. Ba người ngồi bên bậu cửa sổ chơi hết các ván, từ một đồng đến mười sáu đồng. Ta viết $J(10)=5$ để nói "mười đứa trẻ thì ghế số 5 thắng". Chữ $J$ lấy từ tên một người có mặt ở phần ghi chú lịch sử.

![Hình 2. Mười đứa trẻ. Con số nhỏ cạnh mỗi ghế cho biết em ấy ra thứ mấy. Ghế số 5 ở lại.](figs/02-vi.svg)

Alice không viết các ghế thắng thành một hàng dài. Cứ gặp số $1$ là cô xuống dòng.

| Số trẻ | Ghế thắng |
|---|---|
| 1 | 1 |
| 2, 3 | 1, 3 |
| 4, 5, 6, 7 | 1, 3, 5, 7 |
| 8, 9, 10, 11, 12, 13, 14, 15 | 1, 3, 5, 7, 9, 11, 13, 15 |
| 16 | 1 |

Bảng trở về số $1$ khi có $1$, $2$, $4$, $8$ hoặc $16$ đứa trẻ. Mỗi số ấy gấp đôi số trước, và người ta gọi chúng là các **lũy thừa của 2**. Từ đó, cứ thêm một đứa trẻ thì ghế thắng tăng hai, cho đến khi gặp lũy thừa của 2 tiếp theo.

Vậy có thể dự đoán: lấy số trẻ bớt đi lũy thừa của 2 lớn nhất có thể bớt được. Còn dư bao nhiêu thì nhân đôi, rồi cộng một. Với mười đứa trẻ là $10-8=2$, và $2\cdot2+1=5$.

![Hình 3. Ghế thắng khi có từ 1 đến 16 đứa trẻ. Con số leo lên từng nấc hai đơn vị, rồi rơi về 1. Chỉ các chấm là có nghĩa, đường kẻ dùng để nối các chấm cho dễ nhìn.](figs/03-vi.svg)

Dự đoán đúng cả mười sáu lần. Oliver đã chạy về phía mấy chiếc ghế. Nhưng Alice nhớ đến chiếc vòng gỗ bên kia phố, nơi một quy luật đúng năm lần rồi sai. Quy luật này đúng thật, hay từ nãy đến giờ chỉ gặp may?

## Một vòng làm được việc gì?

Bảng cho biết ghế nào thắng, chứ không cho biết vì sao. Ba người bèn quay sang nhìn trò chơi, và hỏi xem chỉ một vòng thôi thì trò chơi biến thành gì.

Lấy mười đứa trẻ. Vòng đầu, các em ở ghế $2$, $4$, $6$, $8$, $10$ đứng lên. Còn lại năm đứa, và ông chủ phố lại đứng trước ghế $1$, chiếc ghế ông sẽ bỏ qua. Thế là ông đang đứng ở đầu một ván năm người! Chỉ có những con số trên ghế là không hợp. Giáo sư Abel viết số mới rồi ghim lên lưng bọn trẻ.

![Hình 4. Mười đứa trẻ trước và sau vòng đầu. Hàng số thứ hai là số mới, ghim trên lưng.](figs/04-vi.svg)

Em mang số $1$ trên lưng ngồi ở ghế $1$, số $2$ ở ghế $3$, số $3$ ở ghế $5$. Lần nào số ghế cũng bằng hai lần số trên lưng, bớt một. Bây giờ chơi ván năm người, và ở ván ấy số $3$ thắng. Em này ngồi ghế $2\cdot3-1=5$. Đáp án là $5$ chính vì vậy.

Khi số trẻ là số lẻ, cuối vòng có khác một chút. Lấy năm đứa. Hai em ở ghế $2$ và ghế $4$ đứng lên, ông chủ phố bỏ qua ghế $5$, nên người ông phải mời ra tiếp theo là em ở ghế $1$. Xong em ấy rồi mới vào ván mới, với hai em ở ghế $3$ và ghế $5$.

![Hình 5. Năm đứa trẻ. Em ở ghế 1 cũng phải ra, và số mới bắt đầu từ ghế 3.](figs/05-vi.svg)

Ở đây số ghế bằng hai lần số trên lưng, *cộng* một. Hai đứa chơi thì đứa thứ nhất thắng, và em ngồi ghế $2\cdot1+1=3$.

Với các số khác cũng vậy. Số trẻ chẵn $2k$ thì còn lại $k$, số trẻ lẻ $2k+1$ cũng còn lại $k$. Vậy

$$\begin{aligned} J(2k)&=2\cdot J(k)-1,\\ J(2k+1)&=2\cdot J(k)+1. \end{aligned}$$

Một quy tắc như thế, tính trường hợp lớn từ trường hợp nhỏ hơn, gọi là **hệ thức truy hồi**. Cùng với $J(1)=1$, ta tìm được ghế thắng cho mọi số. Chẳng hạn đi qua $1$, $2$, $5$ và $10$: $J(2)=2\cdot1-1=1$, rồi $J(5)=2\cdot1+1=3$, rồi $J(10)=2\cdot3-1=5$.

## Dòng này trao cho dòng sau

Giờ thì có thể thử điều dự đoán với mọi số cùng một lúc. Giả sử dự đoán đúng với một dòng trong bảng của Alice, ví dụ dòng từ $4$ đến $7$ đứa trẻ. Với dòng kế tiếp, từ $8$ đến $15$, có còn đúng không?

Lấy một số $n$ ở dòng kế tiếp. Số ấy bằng một lũy thừa của 2 cộng với phần dôi ra, và ta gọi phần dôi ra là $l$. Với $13=8+5$ thì $l=5$. Ta muốn thấy ghế $2l+1$ thắng.

Có hai điều nhỏ giúp được. Thứ nhất, chơi một vòng là ta lùi về dòng ngay trước: có từ $8$ đến $15$ em thì còn lại từ $4$ đến $7$ em. Thứ hai, lũy thừa của 2 ở đây là số chẵn, nên $n$ chẵn thì $l$ chẵn, $n$ lẻ thì $l$ lẻ. Khi cả vòng còn một nửa thì lũy thừa của 2 và phần dôi ra cũng còn một nửa; nếu $l$ lẻ thì trước đó phải bớt thêm một em.

| | $n$ chẵn | $n$ lẻ |
|---|---|---|
| Phần dôi ra sau một vòng | $l:2$ | $(l-1):2$ |
| Ghế thắng ở ván nhỏ: nhân đôi phần dôi ra, cộng một | $l+1$ | $l$ |
| Trở về số ghế cũ | $2(l+1)-1=2l+1$ | $2l+1$ |
| Ví dụ | $12=8+4$. Còn lại $6=4+2$ em, ở ván ấy ghế $5$ thắng, và $2\cdot5-1=9$ | $13=8+5$. Còn lại $6=4+2$ em, ở ván ấy ghế $5$ thắng, và $2\cdot5+1=11$ |

Cả hai trường hợp đều ra $2l+1$, đúng như mong đợi. Vậy nếu một dòng trong bảng đúng thì dòng kế tiếp cũng đúng. Mà dòng đầu thì đúng, vì đứa trẻ ngồi một mình thì cứ thế ngồi lại. Từ dòng một sang dòng hai, từ dòng hai sang dòng ba, cứ thế đến mọi dòng của bảng, dù bảng dài bao nhiêu.

![Hình 6. Ván nào cũng dẫn về một ván chỉ còn một nửa. Dưới số trẻ là ghế thắng. Đi theo nét sang trái thì nhân đôi ghế thắng rồi bớt một, sang phải thì nhân đôi rồi cộng một.](figs/06-vi.svg)

Cách lập luận này gọi là **quy nạp**, và gồm hai phần: *bước cơ sở*, chỉ việc nhìn tận mắt, và *bước quy nạp*, trao điều khẳng định từ dòng này sang dòng kế tiếp. Thiếu bước cơ sở thì không có gì để trao. Thiếu bước quy nạp thì điều khẳng định nằm lại ở dòng đầu.

::: {.verse}
**Từ một chiếc ghế**

| Một người ngồi một ghế,
| Chưa chơi đã thắng ngay.
| Đông hơn, sau vòng một,
| Còn một nửa ngồi đây.
|
| Một nửa, ta đã biết,
| Đổi số ghim trên lưng.
| Dòng này trao dòng kế,
| Trao mãi chẳng hề ngừng.
:::

## Một trăm đứa trẻ

Một chiếc tàu cập bến, một trăm đứa trẻ kéo xuống phố. Lần này Oliver cần biết số ghế, và cần thật nhanh.

Có một lối tắt mà phải biết lý do rồi mới nhìn ra. Nếu số trẻ là một lũy thừa của 2 thì vòng nào cũng bớt đúng một nửa, không dư ai, và ông chủ phố lại về đúng em mà ông bắt đầu. Vậy em ấy ở lại. Với một trăm đứa trẻ, ta chỉ việc đợi đến lúc còn $64$. Muốn thế phải có $36$ em đứng lên, đó là các em ở ghế $2$, $4$, $6$ cho đến $72$. Lúc này còn $64$ em, và em kế tiếp, người được ông chủ phố bỏ qua, ngồi ở ghế $73$.

Oliver ngồi vào ghế $73$. Chuông sắp reo. Bỗng cậu thấy một cô bé đứng dậy đi ra cửa, vì hàng kem vẫn còn vị mâm xôi. Cậu nhẩm $99=64+35$, dịch xuống hai ghế, ngồi vào ghế $71$, và ngồi ở đó đến cuối cùng.

## Khi cách này không giúp được

Gặp cái bảng cứ bắt đầu lại từ đầu, hãy hỏi một bước đi biến bài toán thành gì. Nếu thành chính bài toán ấy với số nhỏ hơn thì ta có hệ thức truy hồi, phần còn lại để quy nạp lo.

Không phải lúc nào cũng khớp đẹp như vậy. Giả sử ông chủ phố mời ra cứ *ba* em thì một em. Với mười đứa trẻ, vòng đầu các em ở ghế $3$, $6$, $9$ đứng lên. Ông bỏ qua ghế $10$, và khi về đến ghế $1$ thì đang đếm dở. Còn lại bảy em, mà bảy không phải một nửa của mười. Ghế thắng là số $4$, trong khi quy tắc lũy thừa của 2 bảo là $5$. Trò chơi khác thì cần hệ thức khác.

## Con đường đã đi

![Hình 7. Từ chiếc ghế thắng một lần đến chiếc ghế ván nào cũng thắng.](figs/07-vi.svg)

Oliver rung chuông rất lâu. Cậu rung xong thì ông Talbrisk đã ngồi bên cái bàn nhỏ cạnh cửa sổ, và nhấc chiếc mũ khỏi cái ghế thứ hai. "Chúng ta chỉ đếm đến năm mươi thôi," ông nói, lần này nói rất khẽ. "Mời khách đi trước." Ở đây không ai bỏ đi mua kem, cũng chẳng có gì giảm đi một nửa. Số năm mươi thì có ai đâu mà mời về. Nếu nhìn vào chỗ bắt đầu mà chẳng thấy gì, thì biết bắt đầu từ đâu?

## Bí mật toán học

> **Hệ thức truy hồi:** quy tắc cho đáp án của trường hợp lớn từ đáp án của trường hợp nhỏ hơn. Muốn có quy tắc ấy, hãy nhìn vào bài toán: sau một bước thì còn lại gì?
>
> **Vòng ghế:** $n$ đứa trẻ ngồi thành vòng, cứ hai em thì một em ra, ghế $2$ ra đầu tiên. Gọi $J(n)$ là ghế của em cuối cùng. Khi đó $J(1)=1$, và với $k\ge1$
>
> $$J(2k)=2J(k)-1,\qquad J(2k+1)=2J(k)+1.$$
>
> Viết $n=2^m+l$ với $0\le l<2^m$, nghĩa là $2^m$ là lũy thừa của 2 lớn nhất không vượt quá $n$. Khi đó $J(n)=2l+1$.
>
> **Quy nạp:** chỉ ra rằng điều khẳng định đúng ở chỗ đầu tiên (*bước cơ sở*). Chỉ ra rằng nếu đã đúng đến đây thì cũng đúng ở chỗ kế tiếp (*bước quy nạp*). Khi đó điều ấy đúng ở mọi chỗ.

Trong $n=2^m+l$, chữ $m$ cho biết số $1$ đã được nhân đôi mấy lần, còn $l$ là số em phải đứng lên trước khi số người còn lại là một lũy thừa của 2. Với $n=100$ ta có $100=2^6+36$, nên $m=6$, $l=36$ và $J(100)=73$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Gọi tên ván chơi theo số người | Oliver ngồi ghế của ván trước | Khỏi lẫn các trường hợp khác nhau |
| Gặp số 1 thì xuống dòng | Cái bảng hình bậc thang | Làm cho quy luật hiện ra |
| Hệ thức truy hồi | Số mới trên lưng | Đưa trường hợp lớn về trường hợp nhỏ |
| Bước cơ sở và bước quy nạp | Dòng này trao cho dòng sau | Một lý do cho mọi trường hợp cùng lúc |
| Đợi đến lũy thừa của 2 | 36 em đứng lên, em kế tiếp là 73 | Lối tắt, tìm thấy sau khi biết lý do |
| Một bước không khớp | Ba em ra một, mười còn bảy | Biết khi nào cần hệ thức khác |

## Thử nghĩ xem

1. Có $25$ đứa trẻ thì ghế nào thắng? Hãy làm bằng hệ thức truy hồi, rồi làm bằng lối tắt.
2. Với những số trẻ nào thì chiếc ghế cuối cùng của vòng thắng?
3. Có người khẳng định: "Nếu số trẻ là một lũy thừa của 2 thì ghế thắng có số lớn hơn số trẻ đúng một." Dùng $J(2k)=2J(k)-1$, hãy kiểm tra rằng bước quy nạp chạy tốt với điều khẳng định này. Vậy sai ở đâu?

::: {.answers}
**Lời giải.** 1. $25=16+9$, nên ghế thắng là $2\cdot9+1=19$. Theo hệ thức: $J(3)=3$, $J(6)=5$, $J(12)=9$, $J(25)=2\cdot9+1=19$. 2. Với $1$, $3$, $7$, $15$ và cứ thế, tức là kém một lũy thừa của 2 đúng một: khi ấy $l$ lớn hết mức có thể. 3. Nếu $J(k)=k+1$ thì $J(2k)=2(k+1)-1=2k+1$, vậy bước quy nạp chạy tốt. Nhưng bước cơ sở sai: với một đứa trẻ, ghế thắng là ghế $1$, không phải ghế $2$. Điều sai ấy có thể truyền từ dòng này sang dòng kia, nhưng không có dòng nào để bắt đầu truyền.
:::

## Ghi chú lịch sử

**Hang đá và cuộc rút thăm.** Ở thế kỷ thứ nhất, nhà sử học Josephus cùng nhiều chiến binh Do Thái trốn trong một cái hang, còn quân La Mã vây bên ngoài. Họ thà chết dưới tay nhau chứ không chịu để bị bắt, và thứ tự do rút thăm quyết định. Chính Josephus kể chuyện này trong cuốn sách về cuộc chiến của người Do Thái. Cuối cùng còn lại ông và một người nữa, và ông viết rằng gọi đó là ngẫu nhiên hay ý Chúa đều được. Trong lời kể của ông không có vòng tròn nào, cũng không có chuyện cứ hai hay ba người thì loại một.

*Nguồn: [Josephus, The Wars of the Jews, quyển III, chương 8](https://www.gutenberg.org/ebooks/2850).*

**Rồi thành một câu đố.** Năm 1612, ở Pháp, Claude Gaspard Bachet cho in một cuốn sách gồm các câu đố về số, trong đó có bài toán mang tên Josephus. Theo bản kể của W. W. Rouse Ball trong cuốn sách về toán học giải trí, có bốn mươi mốt người đứng thành vòng, và cứ ba người thì một người phải chết. Khi ấy chỗ $31$ và chỗ $16$ là hai chỗ còn lại đến cùng. Chúng tôi đã chơi thử với bốn mươi mốt con số, và đúng như vậy.

*Nguồn: [MacTutor, Claude Gaspard Bachet](https://mathshistory.st-andrews.ac.uk/Biographies/Bachet/) và [W. W. Rouse Ball, Mathematical Recreations and Essays](https://www.gutenberg.org/ebooks/26839).*
