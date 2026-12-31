---
title: Mỗi cây một bức điện
form: 2
quote: "Tôi từng gửi nhiều tin buồn và vài lời tỏ tình, nhưng chưa bao giờ gửi bức điện nào toàn số năm."
by: "Nhân viên trạm điện báo trên đảo Cal"
---

Máy điện báo trên đảo Cal chỉ có bảy phím, cho các chữ số từ 1 đến 7. Mỗi chữ số giá một đồng, còn khoảng trống thì không mất tiền, vì máy không gửi khoảng trống. Anh nhân viên đếm bằng một cây bút chì cầm tay, thêm một cây giắt sau tai phòng khi cây thứ nhất đếm nhầm. Oliver cần gửi đi một tấm lưới. Bà Dallisk đang ở nhà, trong xưởng bện thừng bên kia vịnh, và bà muốn biết cáp nối những đảo nào, vì việc gì làm xong bà cũng ghi vào sổ. Vì máy chỉ có bảy phím ấy, các đảo được đánh số theo bảng chữ cái: Arn là 1, Bor là 2, Cal là 3, Dun là 4, Eld là 5, Fyr là 6 và Gor là 7.

Oliver viết *12 25 45 56 36 67*, nghĩa là từ 1 đến 2, từ 2 đến 5, và cứ thế. Sáu sợi cáp, mỗi sợi hai chữ số, là mười hai chữ số, tức mười hai đồng. Cậu nhìn vào ví rồi hỏi có cách nào rẻ hơn không.

Điều đó tùy ở chỗ có bao nhiêu tấm lưới. Nếu chỉ có hai tấm thì một chữ số là đủ để nói rõ tấm nào. Càng có nhiều tấm lưới thì bức điện càng phải dài.

## Mười sáu tấm lưới

Ta thử đếm, và đếm cho bốn đảo trước. Hai đảo nào cũng có thể mắc cáp với nhau. Hai tấm lưới là một nếu có cùng danh sách cáp, còn chỉ cần khác một sợi thì đã là hai tấm. Các đảo mang số và không đổi chỗ cho nhau. Mà tấm lưới là một cây, nên nó có ba sợi cáp và không có vòng.

![Hình 1. Tất cả các tấm lưới trên bốn đảo: bốn ngôi sao và mười hai dãy.](figs/01-vi.svg)

Có hai dạng. Hoặc một đảo mắc cáp với cả ba đảo kia. Đó là một ngôi sao, và có bốn ngôi sao, mỗi đảo làm tâm một lần. Hoặc các đảo nối nhau thành dãy, đảo này tiếp đảo kia. Có $4\cdot 3\cdot 2\cdot 1=24$ cách xếp bốn đảo thành dãy, nhưng mỗi dãy đọc được từ cả hai đầu, nên chỉ có $12$. Không thể có dạng nào khác, vì hoặc có một đảo mang ba sợi cáp, khi ấy là ngôi sao, hoặc không đảo nào mang quá hai sợi, khi ấy chỉ có thể đi tiếp từ đảo này sang đảo kia. Cộng lại là $16$ tấm lưới.

Với hai đảo thì có một tấm lưới. Với ba đảo thì có ba, vì ta được chọn đảo nào ở giữa. Các số ấy bắt đầu bằng $1,3,16$. Ai thích quy luật sẽ thấy $3=3^1$, $16=4^2$, và đoán năm đảo sẽ có $5^3=125$. Nhưng ba con số chưa phải là lý do. Mà sao lại là lũy thừa? $4^2$ chính là số bức điện gồm hai chữ số, nếu mỗi chữ số có thể là 1, 2, 3 hoặc 4. Có lẽ mỗi tấm lưới trên bốn đảo có một bức điện riêng gồm hai chữ số. Nhưng viết theo cách của Oliver thì tấm lưới ba sợi cáp cần sáu chữ số. Làm sao hai chữ số lại đủ được?

## Cách viết một tấm lưới

Alice tìm ra cách làm nhờ một mẹo đã gặp ở truyện 11.2. Tấm lưới nào cũng có lá, tức là đảo chỉ mang một sợi cáp, và nếu gỡ một chiếc lá cùng sợi cáp của nó thì phần còn lại vẫn là một tấm lưới. Thế là cô làm như sau:

*Lấy chiếc lá mang số nhỏ nhất. Ghi lại số của đảo mà nó bám vào. Gỡ chiếc lá đi. Cứ làm như vậy cho đến khi chỉ còn hai đảo.*

Với tấm lưới của Oliver thì được thế này:

| Các lá | Lá nhỏ nhất, gỡ đi | Bám vào đảo nào, ghi lại |
|---|---:|---:|
| 1, 3, 4, 7 | 1 | **2** |
| 2, 3, 4, 7 | 2 | **5** |
| 3, 4, 7 | 3 | **6** |
| 4, 7 | 4 | **5** |
| 5, 7 | 5 | **6** |

![Hình 2. Năm bước, và ô cuối là hai đảo còn lại. Chiếc lá sắp gỡ màu trắng, sợi cáp của nó màu cam. Dưới mỗi bản đồ là bức điện viết được đến lúc ấy.](figs/02-vi.svg)

Cuối cùng còn 6 và 7. Hai đảo này chắc chắn phải nối với nhau, nên không ai cần ghi. Bức điện là *2 5 6 5 6* và giá năm đồng. Với $n$ đảo thì bức điện có $n-2$ con số.

::: {.verse}
**Cách viết một tấm lưới**

| Tìm xem lá bé nhất đâu,
| Ghi ngay số đảo ở đầu đằng xa.
| Rồi thì gỡ lá ấy ra,
| Đến khi chỉ sót hai nhà thì thôi.
:::

## Cách đọc lại

Oliver chưa chịu. "Cậu ghi chỗ chiếc lá bám vào," Oliver nói, "nhưng có ghi đó là chiếc lá nào đâu!" Thế số của chiếc lá mất rồi sao?

Không mất. Hãy nhìn Eld trong bảng. Eld có ba sợi cáp. Lá 2 bám vào Eld bị gỡ, thế là một số 5 được ghi. Lá 4 bám vào Eld bị gỡ, thế là thêm một số 5. Rồi chính Eld thành lá và bị gỡ, sợi cáp cuối cùng của nó không cho số 5 nào. Đảo nào cũng vậy: mỗi láng giềng bị gỡ trước nó làm số của nó được ghi một lần, và bao giờ cũng còn lại đúng một láng giềng, vì đảo ấy hoặc bị gỡ như một chiếc lá, hoặc là một trong hai đảo sau chót. Số lần một đảo được ghi kém số sợi cáp của nó đúng một. *Eld* có ba sợi cáp nên được ghi hai lần, *Bor* có hai sợi nên được ghi một lần, còn lá thì không bao giờ được ghi. **Lá chính là những số vắng mặt trong bức điện.**

Bây giờ thì bà Dallisk đọc được. Bà viết ra các số từ 1 đến 7 rồi đặt *2 5 6 5 6* bên cạnh. Các số 1, 3, 4 và 7 vắng mặt, nhỏ nhất là 1. Thế thì 1 là chiếc lá đầu tiên, và nó bám vào 2. Bà gạch số 1 cùng con số đầu tiên của bức điện, và phần còn lại là bức điện của tấm lưới nhỏ hơn. Lại vẫn câu hỏi ấy.

| Phần còn lại của bức điện | Các số vắng mặt | Sợi cáp |
|---|---|---|
| 2 5 6 5 6 | 1, 3, 4, 7 | 1 đến 2 |
| 5 6 5 6 | 2, 3, 4, 7 | 2 đến 5 |
| 6 5 6 | 3, 4, 7 | 3 đến 6 |
| 5 6 | 4, 7 | 4 đến 5 |
| 6 | 5, 7 | 5 đến 6 |
| hết | 6, 7 | 6 đến 7 |

Đủ cả sáu sợi cáp. Không có bước nào bà được chọn, nên không tấm lưới nào khác có bức điện này.

## Số điện thoại của bà hàng bánh

Buổi tối, có một bức điện đến mà chẳng ai gửi cho bà: *4 4 1 4 7*. Đó là số điện thoại của bà hàng bánh trên đảo Gor, anh nhân viên bấm nhầm phím. Bà Dallisk không biết chuyện ấy. Bà ngồi xuống, đọc như lần trước, rồi vẽ ra một tấm lưới. Vì không biết chỗ của các đảo, bà xếp chúng quanh một đường tròn.

| Phần còn lại của bức điện | Các số vắng mặt | Sợi cáp |
|---|---|---|
| 4 4 1 4 7 | 2, 3, 5, 6 | 2 đến 4 |
| 4 1 4 7 | 3, 5, 6 | 3 đến 4 |
| 1 4 7 | 5, 6 | 5 đến 1 |
| 4 7 | 1, 6 | 1 đến 4 |
| 7 | 4, 6 | 4 đến 7 |
| hết | 6, 7 | 6 đến 7 |

![Hình 3. Tấm lưới từ số điện thoại 4 4 1 4 7, đọc trong sáu bước. Sợi cáp mới màu cam. Các đảo màu trắng đã bị gạch từ trước.](figs/03-vi.svg)

Với năm chữ số *bất kỳ* từ 1 đến 7 thì có làm được không? Đọc không bao giờ bị tắc: số đảo còn lại luôn nhiều hơn số chữ số còn lại trong bức điện đúng hai, nên bao giờ cũng có đảo vắng mặt. Cuối cùng còn hai đảo, và chúng nhận sợi cáp sau chót. Kết quả đúng là một tấm lưới. Muốn thấy điều đó, hãy xem ngược từ cuối lên. Đầu tiên có hai đảo sau chót với sợi cáp của chúng. Rồi mỗi bước ở phía trước treo thêm một đảo mới vào một đảo đã có. Tấm lưới cứ mọc thêm từng chiếc lá, vẫn liền một mảng và không bao giờ có vòng.

Còn một câu hỏi. Nếu Alice viết bức điện cho tấm lưới này, cô có được đúng 4 4 1 4 7 không? Khi đọc, cứ mỗi lần số của một đảo có trong bức điện thì đảo ấy được một sợi cáp. Nó được thêm một sợi nữa lúc bị gạch, hoặc lúc còn lại sau cùng. Số 4 có ba lần trong bức điện, nên Dun có bốn sợi. Các số 2, 3, 5 và 6 vắng mặt, nên mỗi đảo ấy chỉ có một sợi: chúng là lá.

Bây giờ Alice bắt đầu. Cô lấy lá nhỏ nhất, là 2, và ghi láng giềng của nó, là 4. Đó là chữ số đầu tiên. Cô gỡ số 2 đi. Phần còn lại chính là tấm lưới mà bà Dallisk đọc được từ *4 1 4 7* trên các đảo 1, 3, 4, 5, 6 và 7. Lý do lúc nãy lại dùng được: Alice lấy lá 3 và ghi chữ số thứ hai, là 4. Cứ thế, cô được lần lượt từng chữ số cho đến hết.

Tóm lại, mỗi tấm lưới có đúng một bức điện, và mỗi bức điện thuộc về đúng một tấm lưới. Có bao nhiêu bức điện thì có bấy nhiêu tấm lưới. Với bảy đảo, bức điện có năm chỗ, mỗi chỗ là một trong bảy chữ số:

$$7\cdot 7\cdot 7\cdot 7\cdot 7=7^5=16\,807.$$

Với $n$ đảo thì có $n^{n-2}$ tấm lưới. Đó là **công thức Cayley**. Bây giờ quy luật $1,3,16$ đã có lý do, và $125$ rồi $1296$ cho năm đảo và sáu đảo cũng có ngay mà không cần vẽ.

Câu hỏi của Oliver cũng đã có lời đáp. Với bốn chữ số thì chỉ có $7^4=2401$ bức điện, quá ít cho 16 807 tấm lưới. Nếu mọi bức điện phải dài bằng nhau thì không ai làm được với ít hơn năm chữ số.

::: {.verse}
**Điện và lưới**

| Lưới nào cũng có điện riêng,
| Điện nào đọc lại, hiện liền lưới xưa.
| Muốn hay bao lưới, xin thưa:
| Đếm bao bức điện, là vừa bấy nhiêu.
:::

## Hai bức điện lạ

Hôm sau, Oliver muốn biết một bức điện toàn số giống nhau thì cho ra cái gì. Anh nhân viên ghi *5 5 5 5 5* rồi hỏi có phải cậu bị nấc cụt không. Nhưng bà Dallisk hiểu ngay. Eld được ghi năm lần nên có sáu sợi cáp, còn các đảo khác đều là lá: một ngôi sao có Eld ở giữa. Sau đó đến *2 3 4 5 6*. Lần này lá là 1 và 7, và đọc ra thì được 1 đến 2, 2 đến 3, cứ thế, thành một dãy dài từ 1 đến 7.

![Hình 4. Hai bức điện 5 5 5 5 5 và 2 3 4 5 6.](figs/04-vi.svg)

Trong bức điện nào cũng vậy, con số nào có mặt nhiều lần thì đảo ấy mang nhiều sợi cáp.

## Tấm lưới và dạng

Ta đã đếm những tấm lưới có số ghi trên đảo. Nếu xóa các số đi thì chỉ còn lại *dạng*, và khi ấy nhiều tấm lưới trông như nhau. Trên bốn đảo có mười sáu tấm lưới và hai dạng. Trên sáu đảo có $1296$ tấm lưới mà chỉ có sáu dạng.

![Hình 5. Sáu dạng trên sáu đảo, và trong 1296 tấm lưới có bao nhiêu tấm thuộc mỗi dạng.](figs/05-vi.svg)

Có thể tìm từng con số trong hình. Với ngôi sao, chỉ cần chọn đảo ở giữa, nên có $6$ tấm lưới. Với dãy, ta xếp sáu con số theo thứ tự, có $6\cdot 5\cdot 4\cdot 3\cdot 2\cdot 1=720$ cách, và mỗi dãy bị đếm hai lần, nên có $\frac{720}{2}=360$ tấm. Dạng có $120$ tấm thì có một đảo mang bốn sợi cáp. Có $6$ cách chọn đảo ấy, $5$ cách chọn láng giềng mà từ đó lưới đi tiếp, $4$ cách chọn đảo cuối cùng ở phía sau, và $6\cdot 5\cdot 4=120$. Vì số tấm lưới của các dạng khác nhau như thế, nên không thể lấy $1296$ đem chia mà ra số dạng.

## Con đường đã đi

![Hình 6. Con đường của câu chuyện này.](figs/06-vi.svg)

Oliver đã gửi ba bức điện, hết mười lăm đồng. Số điện thoại của bà hàng bánh thì anh nhân viên không tính tiền, vì chính anh bấm nhầm. Rồi Oliver chợt nhớ đến những chiếc cầu. Giữa bảy hòn đảo, cáp không thể mắc tùy ý, mà chỉ treo được dưới mười một chiếc cầu. Phần lớn trong 16 807 tấm lưới cần đến một chiếc cầu không có thật. Còn lại bao nhiêu tấm, và có phải xem từng tấm một không?

## Bí mật toán học

> Cho $V$ là một tập gồm $n\ge 2$ số, chẳng hạn $\{1,2,\dots,n\}$. Hai cây có tập đỉnh $V$ là bằng nhau nếu chúng có cùng tập cạnh.
>
> **Mã Prüfer** của một cây là dãy $(c_1,\dots,c_{n-2})$ có được như sau: ở mỗi bước, bỏ chiếc lá mang số nhỏ nhất và ghi lại láng giềng của nó, cho đến khi còn hai đỉnh.
>
> Một đỉnh $v$ có mặt trong mã đúng $\deg v-1$ lần. Do đó lá là những số không có mặt trong mã.
>
> **Đọc ngược lại.** Ở bước $i$, lấy số nhỏ nhất trong các số còn lại mà không có mặt trong $(c_i,\dots,c_{n-2})$. Nối số ấy với $c_i$ rồi bỏ nó đi. Cuối cùng, nối hai số còn lại với nhau.
>
> Đây là một **song ánh** giữa các cây có tập đỉnh $V$ và các dãy gồm $n-2$ số lấy từ $V$: mỗi cây ứng với đúng một dãy, và mỗi dãy ứng với đúng một cây.
>
> **Công thức Cayley.** Có $n^{n-2}$ cây với tập đỉnh $\{1,2,\dots,n\}$.

Đọc $\deg v$ là "bậc của $v$", tức số cạnh ở $v$, và đọc $n^{n-2}$ là "$n$ mũ $n$ trừ hai". Với $n=2$ thì mã là dãy rỗng, và $2^0=1$ đếm cái cây duy nhất.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tấm lưới có đánh số | Mười sáu bản đồ nhỏ | Nói rõ đang đếm cái gì |
| Bức điện | Gỡ lá nhỏ nhất, ghi láng giềng | Cất một tấm lưới trong $n-2$ con số |
| Các số vắng mặt | Đó là những chiếc lá | Giúp đọc ngược lại |
| Dãy nào cũng là một tấm lưới | Số điện thoại của bà hàng bánh | Làm cho phép đếm chính xác |
| Công thức Cayley | Năm chỗ, mỗi chỗ bảy chữ số | Đếm cây mà không cần vẽ |
| Dạng | Ngôi sao ít tấm lưới, dãy thì nhiều | Một câu hỏi khác với đếm lưới |

## Thử nghĩ xem

1. Có bao nhiêu tấm lưới bảy đảo mà Arn là lá? Hãy nghĩ đến các bức điện.
2. Nếu lúc nào cũng gỡ một chiếc lá *tùy ý* thay vì lá nhỏ nhất mà không nói là lá nào, thì hỏng ở đâu?
3. Có người muốn chọn ngẫu nhiên một trong 16 807 tấm lưới sao cho tấm nào cũng có cơ hội như nhau. Ông có một vòng quay may mắn ghi các số từ 1 đến 7. Ông phải làm thế nào?

::: {.answers}
**Lời giải.**

1. Arn là lá khi và chỉ khi số 1 vắng mặt trong bức điện. Khi ấy mỗi chỗ trong năm chỗ chỉ còn sáu chữ số để chọn, nên có $6^5=7776$ tấm lưới.
2. Cùng một tấm lưới sẽ có nhiều bức điện. Dãy đảo 1, 2, 3, 4 cho *2 3* nếu bắt đầu từ 1 rồi đi tiếp, và cho *3 2* nếu bắt đầu từ 4 rồi gỡ 3. Còn người đọc không biết số vắng mặt nào ứng với chỗ đầu tiên.
3. Ông quay năm lần và đọc kết quả như một bức điện. Mọi dãy năm con số đều có cơ hội như nhau, và mỗi tấm lưới có đúng một dãy.
:::

## Ghi chú lịch sử

**Mười sáu là mười hai cộng bốn.** Năm 1889, Arthur Cayley công bố một bài báo dài ba trang nhan đề "A theorem on trees" (Một định lý về cây). Bài báo mở đầu với bốn điểm mà ông gọi là các nút, và ông đếm như chúng ta: mười hai và bốn, cộng lại là mười sáu. Rồi ông chứng minh định lý cho sáu điểm, được 1296, và nói rằng chứng minh ấy dùng được cho mọi số. Chính ông nhắc đến một công trình của Carl Wilhelm Borchardt. Công thức mang tên Cayley, nhưng Borchardt đã tìm ra từ năm 1860.

*Nguồn: A. Cayley, "A theorem on trees", Collected Mathematical Papers, tập 13, trang 26 đến 28, archive.org/details/collectedmathema13cayluoft; Sally Picciotto, "How to encode a tree", arxiv.org/abs/1710.08463, truy cập ngày 31 tháng 12 năm 2026.*

**Mã số từ sở đo đạc.** Mẹo gỡ chiếc lá nhỏ nhất là của Heinz Prüfer, công bố năm 1918. Trong Chiến tranh thế giới thứ nhất, ông bị gọi vào làm ở một cơ quan đo đạc đất đai và vẽ bản đồ. Borchardt tìm ra con số nhờ một định thức. Chứng minh của Prüfer là chứng minh đầu tiên ghép mỗi cây với một dãy số. Nhan đề bài báo của ông không có chữ "cây". Bài báo viết bằng tiếng Đức, tên là "Một chứng minh mới cho một định lý về hoán vị".

*Nguồn: MacTutor History of Mathematics, "Heinz Prüfer", mathshistory.st-andrews.ac.uk/Biographies/Prufer; Eric W. Weisstein, "Prüfer Code", mathworld.wolfram.com/PrueferCode.html; Sally Picciotto, "How to encode a tree", arxiv.org/abs/1710.08463, truy cập ngày 31 tháng 12 năm 2026.*
