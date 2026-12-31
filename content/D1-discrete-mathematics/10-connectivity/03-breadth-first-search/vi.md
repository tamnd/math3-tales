---
title: Những vòng sóng quanh hòn đá
form: 2
quote: "Tôi không bao giờ tung tin đồn. Tôi chỉ chuyển tiếp thôi."
by: "Người gác Đảo Lưới"
---

Giáo sư không câu được con cá nào, và đó là sự thật cho đến khi câu chuyện qua cây cầu đầu tiên.

Ông đứng cả ngày trên Đảo Cá với chiếc cần câu, và cuối ngày trong giỏ chỉ có một cái bánh kẹp. Người gác Đảo Cá trông thấy, kể lại cho hàng xóm, và ông ấy là người thật thà. Nhưng chuyện đã sang cầu thì chẳng muốn đến nơi tay không. Qua cây cầu đầu tiên, con cá chưa từng có ấy dài một gang. Cứ thêm một cây cầu, cá lại dài thêm một gang nữa.

![Hình 1. Con cá trên đường từ Đảo Cá đến Đảo Cối. Mỗi cây cầu làm cá dài thêm một gang.](figs/01-vi.svg)

Ở Quần đảo, đảo nào cũng giữ một tục lệ xưa. Người ta tin chuyện kể đến tai mình đầu tiên, rồi lập tức kể tiếp qua mọi cây cầu của đảo. Ai đến sau với chuyện khác thì sẽ nghe câu trả lời: cảm ơn, chúng tôi biết cả rồi. Cây cầu nào cũng mất chừng ấy thời gian, vừa bằng một tách trà.

Buổi sáng, Alice và Oliver đi một vòng để thu thập các câu chuyện. Ở lò bánh trên Đảo Rêu, cá dài hai gang. Trên Đảo Dê, ba gang. Trên Đảo Cối, ông chủ cối xay xòe bàn tay đo lên mặt bàn, một, hai, ba, bốn, rồi gọi vợ ra làm chứng. Oliver bực mình vì sao người ta nói dối nhiều thế. Alice thì không. Cô để ý thấy những lời nói dối ấy rất có trật tự. **Con cá dài mấy gang thì tin đã đi qua mấy cây cầu.** Vậy có thể hỏi: ở mỗi đảo con số ấy là bao nhiêu, và đó có thật là số nhỏ nhất có thể không?

## Tin lan theo từng vòng

Ném một hòn đá xuống ao, một vòng sóng chạy ra ngoài, khóm lau gần lay động trước, khóm lau xa lay động sau. Tin từ Đảo Cá cũng đi như vậy. Trước hết là những đảo có cầu nối với Cá: Lưới, Muối, Chuông và Diều. Cả bốn đảo đều nghe "một gang". Hết một tách trà nữa thì đến lượt hàng xóm của các đảo ấy, nếu họ chưa biết gì, và cứ thế tiếp tục.

![Hình 2. Vẫn bản đồ ở truyện 10.1, vẽ lại theo chiều dài con cá. Mỗi cột là một vòng.](figs/02-vi.svg)

| Chiều dài con cá | Các đảo |
|---:|---|
| 0 | Cá |
| 1 | Chuông, Diều, Lưới, Muối |
| 2 | Ốc, Rêu, Thuyền |
| 3 | Dê, Đèn |
| 4 | Cối |

Số cây cầu ít nhất phải qua để đi từ đảo này đến đảo kia gọi là **khoảng cách** giữa hai đảo. Khoảng cách kiểu này không đo bằng mét hay bằng dặm, cầu dài hay cầu ngắn cũng tính là một. Từ Cá đến Cối, khoảng cách là bốn.

Ở Đảo Thuyền, tin đến hai lần cùng một lúc, một lần từ Lưới và một lần từ Muối, và lần nào con cá cũng dài hai gang. Thế nên chẳng ai cãi ai. Chuyện này đáng để nghĩ thêm, vì đã có thể khác đi. Liệu có đảo nào nghe về con cá dài trước, rồi mới nghe về con cá ngắn hơn không? Nếu có thì câu chuyện đến trước lại sai, và tục lệ của các đảo là một tục lệ dở.

## Danh sách chờ

Alice muốn tìm ra những con số ấy bằng bút chì, mà bút chì thì mỗi lúc chỉ làm được một việc. Vì vậy cô lập một danh sách chờ. Đứng đầu là Cá, với số $0$.

Quy tắc như sau. **Lấy đảo đứng đầu ra khỏi danh sách. Xem các đảo hàng xóm. Hàng xóm nào chưa có số thì nhận số của đảo này cộng một, rồi vào đứng cuối danh sách.** Danh sách trống là xong việc. Nếu một đảo có nhiều hàng xóm mới, Alice ghi chúng theo thứ tự Chuông, Diều, Lưới, Muối, Ốc, Rêu, Thuyền, Dê, Đèn, Cối.

| Lấy ra | Đảo mới và số của đảo | Còn chờ |
|---|---|---|
| Cá | Chuông 1, Diều 1, Lưới 1, Muối 1 | Chuông, Diều, Lưới, Muối |
| Chuông | Ốc 2 | Diều, Lưới, Muối, Ốc |
| Diều | Rêu 2 | Lưới, Muối, Ốc, Rêu |
| Lưới | Thuyền 2 | Muối, Ốc, Rêu, Thuyền |
| Muối | không có | Ốc, Rêu, Thuyền |
| Ốc | không có | Rêu, Thuyền |
| Rêu | Dê 3, Đèn 3 | Thuyền, Dê, Đèn |
| Thuyền | không có | Dê, Đèn |
| Dê | Cối 4 | Đèn, Cối |
| Đèn | không có | Cối |
| Cối | không có | trống |

Cần nhớ rằng mỗi đảo nhận số ngay khi *vào* danh sách, chứ không đợi đến lượt mình. Ở hàng thứ tư, Lưới đưa Thuyền vào danh sách. Sang hàng thứ năm, Muối cũng có cầu sang Thuyền, nhưng Thuyền đã có số nên không vào lần nữa. Mỗi đảo được lấy ra đúng một lần, cho nên mười một hàng là đủ.

![Hình 3. Danh sách chờ sau ba hàng đầu của bảng. Đảo đứng đầu đi ra, đảo mới vào ở cuối.](figs/03-vi.svg)

Cách làm này gọi là **tìm kiếm theo chiều rộng**: xong hết những chỗ gần rồi mới đi xa hơn. Danh sách chờ là một **hàng đợi**, như ở hiệu bánh mì. Ai đến trước thì mua trước, không ai được chen ngang.

## Vì sao chuyện đến trước là chuyện đúng

Danh sách này lúc nào trông cũng hơi buồn tẻ, và cái hay là ở đó. Các số 1 đứng trước. Trong lúc lấy các số 1 ra, các số 2 vào đứng phía sau. Khi số 1 cuối cùng đi khỏi, chỉ còn toàn số 2, và trong lúc lấy các số 2 ra thì các số 3 lại vào. Vì thế, các số trong danh sách luôn xếp từ bé đến lớn, và không bao giờ chênh nhau quá một.

Từ đó có câu nâng đỡ cả câu chuyện: **không cây cầu nào nhảy qua một vòng.** Khi lấy ra một đảo mang số $k$, hàng xóm nào chưa có số sẽ nhận $k+1$. Hàng xóm nào đã có số thì đã nhận từ trước, nên số ấy cũng nhiều nhất là $k+1$. Không hàng xóm nào có số lớn hơn thế.

![Hình 4. Cầu dẫn sang vòng kế tiếp, về vòng trước, hoặc nằm ngay trong một vòng như cây cầu nối Chuông với Diều. Cây cầu vẽ nét đứt không thể có: nếu có, Dê đã nhận số hai.](figs/04-vi.svg)

Bây giờ lấy một đường đi bất kỳ từ Cá đến Cối, muốn khôn khéo tắt ngang thế nào cũng được. Đường ấy bắt đầu ở số $0$ và phải lên đến số $4$, mà mỗi cây cầu chỉ làm con số tăng nhiều nhất một. Vậy phải qua ít nhất bốn cây cầu. Đó là lý do không có đường nào ngắn hơn, và lý do ấy đúng với mọi đảo, mọi bản đồ. Còn việc bốn cây là đủ thì con cá đã chứng tỏ rồi: chính nó đi như thế.

## Ai kể cho ông?

Oliver đang ở Đảo Cối và muốn sang Đảo Cá, nơi có cái bánh kẹp. Cậu hỏi ông chủ cối xay đường ngắn nhất. Ông không biết. Ông chỉ biết ai đã kể cho mình chuyện con cá.

Biết thế là đủ. Ông nghe từ Dê. Người gác Đảo Dê nghe từ Rêu, Rêu nghe từ Diều, còn Diều nghe từ Cá. Cứ mỗi bước, con số lại giảm đi một, nên lối đi này có đúng bốn cây cầu, mà ta vừa thấy không ai đi được với ít cầu hơn.

![Hình 5. Mỗi đảo chỉ về phía đảo đã kể cho mình đầu tiên. Các mũi tên đậm là lối đi từ Cối về Cá.](figs/05-vi.svg)

Vậy là Alice không cần ghi lại từng lối đi. Cạnh mỗi đảo cô ghi một cái tên, "nghe từ ai", tất cả mười cái tên, và nhờ đó cô chỉ được cho bất cứ ai một đường ngắn nhất về Đảo Cá. Trong mười ba cây cầu có ba cây không xuất hiện. Đường về Cá không cần đến chúng, nhưng thế không có nghĩa là mất chúng thì chẳng ai tiếc.

## Oliver cải chính tin đồn

Oliver bèn lên đường nói cho mọi người biết sự thật. Từ Cá cậu chạy sang Lưới, từ đó chạy tiếp sang Thuyền, rồi sang Muối, lúc nào cũng chạy tới một đảo cậu chưa ghé. Chỉ khi không còn đảo mới cậu mới quay lui. Đến tối thì cậu đã ghé khắp nơi. Cậu rất tự hào, và đã đếm số cầu trên lối cậu đi đến từng đảo.

![Hình 6. Cuộc chạy của Oliver. Các con số đếm những cây cầu cậu đã qua kể từ Cá. Muối có cầu nối với Cá, vậy mà lại mang số ba.](figs/06-vi.svg)

| Đảo | Chuông | Diều | Lưới | Muối | Ốc | Rêu | Thuyền | Dê | Đèn | Cối |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Khoảng cách | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 3 | 4 |
| Oliver | 1 | 2 | 1 | 3 | 2 | 3 | 2 | 4 | 6 | 5 |

Cậu cũng tìm được đủ mọi người. Nhưng sáu con số của cậu lớn quá mức, và Đèn mang số sáu trong khi chỉ cần ba. Oliver luôn chạy tiếp từ đảo mới nhất, chứ không phải từ đảo đã chờ lâu nhất. Cậu không dùng hàng đợi mà dùng một chồng, như chồng đĩa: cái đặt lên sau cùng thì lấy ra trước tiên. Muốn biết *có đến được* hay không thì cách nào cũng tốt. Muốn biết *xa bao nhiêu* thì tất cả nằm ở thứ tự.

## Đảo nào xa đảo nào nhất?

Alice lập lại bảng cho từng đảo trong mười một đảo, mỗi lần bắt đầu từ một đảo. Lần nào cũng có ba điều đúng. Khoảng cách chỉ bằng $0$ khi từ một đảo đến chính đảo ấy. Đi và về cách nhau như nhau. Và ghé thêm một nơi thì không bao giờ ngắn hơn:

$$d(\text{Thuyền},\text{Đèn})\le d(\text{Thuyền},\text{Cá})+d(\text{Cá},\text{Đèn})=2+3=5$$

Ở đây $d$ là khoảng cách. Lý do rất đơn giản: lối ghé ngang nơi kia cũng là một trong các lối, còn khoảng cách thuộc về lối ngắn nhất trong tất cả. Lần này khoảng cách đúng bằng năm, chính là năm cây cầu đáng lẽ đã tiết kiệm cho con mèo thêm hai con cá trích. Còn từ Chuông đến Diều mà ghé qua Cá thì mất hai cây cầu, trong khi hai đảo có cầu nối nhau, nên khoảng cách là một. Quy tắc này gọi là **bất đẳng thức tam giác**.

![Hình 7. Ghé thêm một nơi không bao giờ làm đường ngắn hơn: bên trái không mất thêm gì, bên phải mất thêm một cây cầu.](figs/07-vi.svg)

Khoảng cách lớn nhất trên bản đồ là sáu, từ Thuyền đến Cối. Số ấy gọi là **đường kính** của bản đồ, dù ở đây chẳng có gì tròn. Tin đồn bắt đầu từ chỗ bất tiện nhất thì phải sáu tách trà mới đến tai tất cả mọi người.

Còn những bến đò ngoài vịnh? Họ chẳng nghe gì về con cá, vì không có cây cầu nào dẫn ra đó. Tin không đến muộn, mà là không bao giờ đến. Người ta viết $\infty$, đọc là vô cực, cho khoảng cách như thế, và ông gác bến J thấy vậy là vừa ý.

## Con đường đã đi

![Hình 8. Từ tin đồn đến đường ngắn nhất.](figs/08-vi.svg)

Buổi tối, Alice ghi lại cuộc đời của con cá:

::: {.verse}
**Con cá lớn dần**

| Ông câu chẳng được cá đâu,
| Tin đi một nhịp qua cầu, dài ra.
| Một gang ở Lưới, gần nhà,
| Hai gang ở Ốc, ba là ở Dê.
| Cối thì đồn bốn, say mê:
| Cá to cỡ ấy, chở về mấy xe.
| Bao nhiêu gang cá, cứ khoe,
| Bấy nhiêu nhịp cách, ta nghe biết liền.
:::

Bà Brennisk ngồi nghe, nhưng mắt không rời bản đồ. Cả phần bên phải, gồm Rêu, Dê, Cối và Đèn, đều nhận tin qua một cây cầu duy nhất, cây cầu từ Diều sang Rêu. "Cây ấy mà gãy," bà nói, "thì bên đó sẽ chẳng còn nghe được gì nữa." Những cây cầu nào có nhiều thứ trông vào đến thế? Và làm sao tìm ra chúng ở nơi không ai có bản đồ?

## Bí mật toán học

> Cho $G$ là một đồ thị. **Khoảng cách** $d(u,v)$ là độ dài của một đường đi ngắn nhất từ $u$ đến $v$. Nếu không có đường đi nào, ta viết $d(u,v)=\infty$.
>
> **Tìm kiếm theo chiều rộng từ $s$.** Cho $s$ số $0$ và đưa vào hàng đợi. Chừng nào hàng đợi chưa trống, lấy đỉnh đầu tiên $u$ ra. Mỗi đỉnh kề với $u$ mà chưa có số thì nhận số của $u$ cộng $1$, ghi nhớ $u$, rồi vào cuối hàng đợi.
>
> **Khi kết thúc, số của mỗi đỉnh $v$ chính là $d(s,v)$.** Đỉnh nào không có số thì từ $s$ không đi đến được. Từ $v$ lần ngược theo các đỉnh đã ghi nhớ, ta được một đường đi ngắn nhất về $s$.
>
> **Các quy tắc của khoảng cách:** $d(u,v)=0$ chỉ khi $u=v$, $\ d(u,v)=d(v,u)$, và
>
> $$d(u,w)\le d(u,v)+d(v,w).$$
>
> **Đường kính** của đồ thị liên thông là khoảng cách lớn nhất giữa hai đỉnh.

Cách đọc các ký hiệu: $s$ là đảo nơi tin bắt đầu, còn $d(u,v)$ là một con số thuộc về hai đảo. Cách tìm này xét mỗi đảo một lần và mỗi cây cầu từ cả hai đầu. Vì thế, với $n$ đảo và $m$ cây cầu thì mất khoảng $n+2m$ bước nhỏ. Với bản đồ của chúng ta, đó là $11+26=37$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Khoảng cách | Chiều dài con cá | Nói hai nơi xa nhau bao nhiêu |
| Hàng đợi | Dòng người ở hiệu bánh mì | Xong chỗ gần rồi mới đến chỗ xa |
| Vòng | Sóng quanh hòn đá | Gom những nơi có cùng khoảng cách |
| Không cây cầu nào nhảy qua vòng | Mỗi cây cầu một gang | Biết chắc không có đường ngắn hơn |
| Nghe từ ai | Ông chủ cối xay nghe từ Dê | Tìm một đường ngắn nhất để về |
| Chồng | Oliver cứ chạy tiếp mãi | Tìm được mọi nơi, nhưng không ra khoảng cách |
| Đường kính | Sáu tách trà từ Thuyền đến Cối | Trường hợp chậm nhất của tin tức |

## Thử nghĩ xem

1. Lần này tin đồn bắt đầu ở Đảo Đèn, vì con mèo vừa gây chuyện ở đó. Những đảo nào nghe "một gang", và ở Đảo Thuyền con cá dài mấy gang?
2. Hai đảo có cầu nối nhau. Một đảo cách Cá một khoảng bằng $5$. Đảo kia có thể cách Cá bao nhiêu?
3. Có người xây một cây cầu mới từ Muối sang Rêu. Trong bảng các vòng, những con số nào thay đổi?

::: {.answers}
**Lời giải.** 1. Rêu và Cối nghe "một gang". Sau đó Dê và Diều có số hai, Cá và Chuông số ba, Lưới, Muối và Ốc số bốn, còn Thuyền số năm. 2. Chỉ có thể là $4$, $5$ hoặc $6$, vì không cây cầu nào nhảy qua một vòng, dù theo chiều nào. 3. Không số nào. Muối có số một, Rêu có số hai, nên cây cầu ấy dẫn từ một vòng sang vòng kế tiếp. Tin qua cầu ấy đến Rêu vẫn là "hai gang", và cùng lúc với trước kia.
:::

## Ghi chú lịch sử

**Con robot không tìm đường ngắn nhất.** Khoảng năm 1950, Claude Shannon làm ra "Theseus", một con robot biết tìm đường trong mê cung. Về sau Edward Moore kể lại rằng cách làm trong truyện này bắt nguồn từ đó. Khi người ta cho robot chạy trong một mê cung có nhiều lời giải, một người khách hỏi vì sao không làm cho nó luôn tìm được đường ngắn nhất. Shannon và Moore mỗi người bèn thử tìm một cách làm đỡ tốn công cho máy. Moore tìm ra "Algorithm A" và trình bày vào năm 1957. Cũng đã có người đi trước: chương trình năm 1945 của Konrad Zuse, trong ghi chú của truyện trước, đã duyệt đồ thị theo cách này.

*Nguồn: J. Erickson, "Algorithms", chương 8, ghi chú lịch sử về tìm kiếm theo chiều rộng.*
