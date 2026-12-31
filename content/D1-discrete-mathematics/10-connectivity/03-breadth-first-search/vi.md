---
title: Những vòng sóng quanh hòn đá
form: 2
quote: "Tôi không bao giờ tung tin đồn. Tôi chỉ chuyển tiếp thôi."
by: "Người gác Đảo Lưới"
---

Giáo sư không câu được con cá nào, và đó là sự thật cho đến khi câu chuyện qua cây cầu đầu tiên.

Ông đứng cả ngày trên Đảo Cá với chiếc cần câu, và cuối ngày trong giỏ chỉ có một cái bánh kẹp. Người gác Đảo Cá trông thấy, kể lại cho hàng xóm, và ông ấy là người thật thà. Nhưng chuyện đã sang cầu thì chẳng muốn đến nơi tay không. Qua cây cầu đầu tiên, con cá chưa từng có ấy dài một gang. Cứ thêm một cây cầu, cá lại dài thêm một gang nữa.

![Hình 1. Con cá trên đường từ Đảo Cá đến Đảo Cối. Mỗi cây cầu làm cá dài thêm một gang.](figs/01-vi.svg)

Ở Quần đảo, đảo nào cũng giữ một tục lệ xưa. Người ta tin chuyện kể đến tai mình đầu tiên, rồi lập tức kể tiếp qua mọi cây cầu của đảo. Ai đến sau với chuyện khác thì sẽ nghe câu trả lời: cảm ơn, chúng tôi biết cả rồi. Qua cây cầu nào cũng mất ngần ấy thời gian: vừa uống xong một tách trà.

Buổi sáng, Alice và Oliver đi khắp các đảo để thu thập các câu chuyện. Ở lò bánh trên Đảo Rêu, cá dài hai gang. Trên Đảo Dê, ba gang. Trên Đảo Cối, ông chủ cối xay xòe bàn tay đo lên mặt bàn, một, hai, ba, bốn, rồi gọi vợ ra làm chứng. Oliver bực mình vì sao người ta nói dối nhiều thế. Alice thì không. Cô để ý thấy những lời nói dối ấy rất có trật tự. **Con cá dài mấy gang thì tin đã đi qua mấy cây cầu.** Vậy có thể hỏi: ở mỗi đảo con số ấy là bao nhiêu, và đó có thật là số nhỏ nhất có thể không?

## Tin lan theo từng lớp

Ném một hòn đá xuống ao, một vòng sóng chạy ra ngoài, khóm lau gần lay động trước, khóm lau xa lay động sau. Tin từ Đảo Cá cũng đi như vậy. Trước hết là những đảo có cầu nối với Cá: Lưới, Muối, Chuông và Diều. Cả bốn đảo đều nghe "một gang". Hết một tách trà nữa thì đến lượt hàng xóm của các đảo ấy, nếu họ chưa biết gì, và cứ thế tiếp tục. Ta gọi các đảo nghe tin cùng một lúc là một **lớp**.

![Hình 2. Vẫn bản đồ ở truyện 10.1, vẽ lại theo chiều dài con cá. Mỗi cột là một lớp.](figs/02-vi.svg)

| Chiều dài con cá | Các đảo |
|---:|---|
| 0 | Cá |
| 1 | Chuông, Diều, Lưới, Muối |
| 2 | Ốc, Rêu, Thuyền |
| 3 | Dê, Đèn |
| 4 | Cối |

Số cây cầu ít nhất phải qua để đi từ đảo này đến đảo kia gọi là **khoảng cách** giữa hai đảo. Khoảng cách kiểu này không đo bằng mét hay bằng dặm, cầu dài hay cầu ngắn cũng tính là một. Từ Cá đến Cối, khoảng cách là bốn.

Ở Đảo Thuyền, tin đến hai lần cùng một lúc, một lần từ Lưới và một lần từ Muối, và lần nào con cá cũng dài hai gang. Thế nên chẳng ai cãi ai. Nhưng liệu có đảo nào nghe về con cá dài trước, rồi mới nghe về con cá ngắn hơn không? Nếu có thì câu chuyện đến trước lại sai, và tục lệ ấy là một tục lệ dở.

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

![Hình 3. Danh sách chờ lúc đầu và sau mỗi hàng trong ba hàng đầu của bảng. Đảo đứng đầu đi ra, đảo mới vào ở cuối.](figs/03-vi.svg)

Cách làm này gọi là **tìm kiếm theo chiều rộng**: xong hết những chỗ gần rồi mới đi xa hơn. Danh sách chờ là một **hàng đợi**, như ở hiệu bánh mì: ai đến trước thì mua trước.

## Vì sao chuyện đến trước là chuyện đúng

Trong danh sách, các đảo mang số 1 đứng trước. Trong lúc lấy chúng ra, các đảo mang số 2 vào đứng ở cuối. Khi đảo mang số 1 cuối cùng đi khỏi, chỉ còn toàn đảo mang số 2, và trong lúc lấy chúng ra thì các đảo mang số 3 lại vào. Vì thế các con số được phát ra theo thứ tự từ bé đến lớn, hết lớp này mới đến lớp sau, đúng như tin đồn lan đi. Bút chì mỗi lúc chỉ làm được một đảo, mà vẫn ra đúng những con số của con cá, là nhờ vậy.

Từ đó suy ra điều then chốt: **không cây cầu nào nhảy qua một lớp.** Khi lấy ra một đảo mang số $k$, hàng xóm nào chưa có số sẽ nhận $k+1$. Hàng xóm nào đã có số thì đã nhận từ trước. Các số phát ra không bao giờ giảm, nên số nhận trước ấy cũng nhiều nhất là $k+1$.

![Hình 4. Cầu dẫn sang lớp kế tiếp, về lớp trước, hoặc nằm ngay trong một lớp như cây cầu nối Chuông với Diều. Cây cầu vẽ nét đứt không thể có: nếu có, Dê đã nhận số 2.](figs/04-vi.svg)

Bây giờ lấy một đường đi nào đó từ Cá đến Cối, tha hồ tìm lối tắt. Đường ấy bắt đầu ở số $0$ và phải lên đến số $4$, mà mỗi cây cầu chỉ làm con số tăng nhiều nhất một. Vậy phải qua ít nhất bốn cây cầu. Không có đường nào ngắn hơn, và lý do ấy đúng với mọi đảo, mọi bản đồ. Còn việc bốn cây là đủ thì con cá đã chứng tỏ rồi.

Tất cả những điều này cần một điều kiện: qua cầu nào cũng mất thời gian như nhau. Giả sử cây cầu từ Cá sang Diều phải mất năm tách trà. Khi ấy Diều sẽ nghe tin từ Chuông trước, sau hai tách trà, và nghe là cá dài hai gang. Chuyện đến trước lại sai, vì Diều chỉ cách Cá một cây cầu. Nếu thời gian qua các cầu khác nhau thì phải dùng cách làm khác.

## Ai kể cho ông?

Oliver đang ở Đảo Cối và muốn sang Đảo Cá, nơi có cái bánh kẹp. Cậu hỏi ông chủ cối xay đường ngắn nhất. Ông không biết. Ông chỉ biết ai đã kể cho mình chuyện con cá.

Biết thế là đủ. Có hai người đến kể cùng một lúc, một từ Dê và một từ Đèn, và ông nhớ người ở Dê. Người gác Đảo Dê nghe từ Rêu, Rêu nghe từ Diều, còn Diều nghe từ Cá. Cứ mỗi bước, con số lại giảm đi một, nên lối đi này có đúng bốn cây cầu, mà ta vừa thấy không ai đi được với ít cầu hơn.

![Hình 5. Mỗi đảo chỉ về một đảo đã kể cho mình đầu tiên. Các mũi tên đậm là lối đi từ Cối về Cá.](figs/05-vi.svg)

Vậy là Alice không cần ghi lại từng lối đi. Cạnh mỗi đảo cô ghi một cái tên, "nghe từ ai", tất cả mười cái tên, và nhờ đó cô chỉ được cho bất cứ ai một đường ngắn nhất về Đảo Cá. Trong mười ba cây cầu có ba cây không xuất hiện, vì đường về Cá không cần đến chúng.

## Oliver cải chính tin đồn

Oliver bèn lên đường nói cho mọi người biết sự thật. Từ Cá cậu chạy sang Lưới, từ đó chạy tiếp sang Thuyền, rồi sang Muối, lúc nào cũng chạy tới một đảo cậu chưa ghé. Chỉ khi không còn đảo mới cậu mới quay lui. Đến tối thì cậu đã ghé khắp nơi, và đã đếm số cầu trên lối cậu đi đến từng đảo.

![Hình 6. Cuộc chạy của Oliver. Các con số đếm những cây cầu cậu đã qua kể từ Cá. Muối có cầu nối với Cá, vậy mà lại mang số ba.](figs/06-vi.svg)

| Đảo | Chuông | Diều | Lưới | Muối | Ốc | Rêu | Thuyền | Dê | Đèn | Cối |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Khoảng cách | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 3 | 4 |
| Oliver | 1 | 2 | 1 | 3 | 2 | 3 | 2 | 4 | 6 | 5 |

Cậu cũng tìm được đủ mọi người. Nhưng sáu con số của cậu lớn quá mức, và Đèn mang số sáu trong khi chỉ cần ba. Danh sách của Alice phục vụ đảo đã chờ lâu nhất. Oliver thì luôn chạy tiếp từ đảo mới nhất. Các đảo của cậu xếp thành một chồng như chồng đĩa, sinh viên tin học gọi là **ngăn xếp**: dưới cùng là Cá, trên đó là Lưới, rồi Thuyền, rồi Muối. Muối không còn hàng xóm mới, nên cậu nhấc Muối ra, rồi nhấc Thuyền, rồi nhấc Lưới, và về đến Cá thì thấy còn Chuông. Cả hai cách đều đến được mọi đảo có thể đến. Nhưng chỉ hàng đợi mới cho đúng khoảng cách.

## Đảo nào xa đảo nào nhất?

Alice lập lại bảng cho từng đảo trong mười một đảo, mỗi lần bắt đầu từ một đảo. Lần nào cũng có ba điều đúng. Khoảng cách chỉ bằng $0$ khi từ một đảo đến chính đảo ấy. Đi và về cách nhau như nhau. Và ghé thêm một nơi thì không bao giờ ngắn hơn, chẳng hạn:

$$d(\text{Thuyền},\text{Đèn})\le d(\text{Thuyền},\text{Cá})+d(\text{Cá},\text{Đèn})=2+3=5$$

Ở đây $d$ là khoảng cách. Lý do rất đơn giản: đi ghé qua nơi kia cũng là một cách đi, mà khoảng cách là độ dài của cách đi ngắn nhất. Lần này khoảng cách đúng bằng năm. Còn từ Chuông đến Diều mà ghé qua Cá thì mất hai cây cầu, trong khi hai đảo có cầu nối nhau, nên khoảng cách là một. Quy tắc này gọi là **bất đẳng thức tam giác**.

![Hình 7. Ghé thêm một nơi không bao giờ làm đường ngắn hơn: bên trái không mất thêm gì, bên phải mất thêm một cây cầu.](figs/07-vi.svg)

Khoảng cách lớn nhất trên bản đồ là sáu, từ Thuyền đến Cối. Số ấy gọi là **đường kính** của bản đồ. Tin đồn mà xuất phát từ Thuyền hoặc từ Cối thì phải sáu tách trà mới đến tai mọi người.

Những bến đò ngoài vịnh thì chẳng bao giờ nghe về con cá, vì không có cây cầu nào dẫn ra đó. Người ta viết $\infty$, đọc là vô cực, cho khoảng cách như thế.

## Con đường đã đi

![Hình 8. Từ tin đồn đến đường ngắn nhất.](figs/08-vi.svg)

Buổi tối, Alice ghi lại cuộc đời của con cá:

::: {.verse}
**Con cá lớn dần**

|     Ông câu chẳng được cá đâu,
| Tin vừa sang một cây cầu đã to.
|     Rêu đồn hai, Dê lại cho
| Ba gang mới đủ, Cối đo bốn rồi.
|     Mỗi cầu thêm một gang thôi,
| Nghe dài mấy, biết xa xôi chừng nào.
|     Kể thì dối, chẳng hề sao:
| Cầu bao nhiêu chiếc, cá bao nhiêu gang.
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
| Lớp | Sóng quanh hòn đá | Gom những nơi có cùng khoảng cách |
| Không cây cầu nào nhảy qua một lớp | Mỗi cây cầu một gang | Biết chắc không có đường ngắn hơn |
| Nghe từ ai | Ông chủ cối xay nhớ người ở Dê | Tìm một đường ngắn nhất để về |
| Ngăn xếp | Oliver chạy tiếp từ cái đĩa trên cùng | Tìm được mọi nơi, nhưng không ra khoảng cách |
| Đường kính | Sáu tách trà từ Thuyền đến Cối | Trường hợp chậm nhất của tin tức |

## Thử nghĩ xem

1. Lần này tin đồn bắt đầu ở Đảo Đèn, vì con mèo vừa gây chuyện ở đó. Những đảo nào nghe "một gang", và ở Đảo Thuyền con cá dài mấy gang?
2. Hai đảo có cầu nối nhau. Một đảo cách Cá một khoảng bằng $5$. Đảo kia có thể cách Cá bao nhiêu?
3. Có người xây một cây cầu mới từ Muối sang Rêu. Trong bảng các lớp, những con số nào thay đổi?

::: {.answers}
**Lời giải.** 1. Rêu và Cối nghe "một gang". Sau đó Dê và Diều nghe "hai gang", Cá và Chuông ba, Lưới, Muối và Ốc bốn, còn Thuyền năm. 2. Chỉ có thể là $4$, $5$ hoặc $6$, vì không cây cầu nào nhảy qua một lớp, dù theo chiều nào. 3. Không số nào. Muối có số 1, Rêu có số 2, nên cây cầu ấy dẫn từ một lớp sang lớp kế tiếp. Tin qua cầu ấy đến Rêu vẫn là "hai gang", và cùng lúc với trước kia.
:::

## Ghi chú lịch sử

**Con robot không tìm đường ngắn nhất.** Khoảng năm 1950, Claude Shannon làm ra "Theseus", một con robot biết tìm đường trong mê cung. Về sau Edward Moore kể lại cách làm trong truyện này bắt nguồn từ đó ra sao: "Khi chiếc máy này được dùng với một mê cung có nhiều lời giải, một người khách hỏi vì sao không làm cho nó luôn tìm được đường ngắn nhất. Shannon và tôi, mỗi người đều thử tìm những phương pháp tiết kiệm để máy làm việc đó." Moore tìm ra "Algorithm A" và trình bày vào năm 1957. Tất cả bắt đầu từ một câu hỏi đơn giản của một người khách. Cũng đã có người đi trước: chương trình năm 1945 của Konrad Zuse, trong ghi chú của truyện trước, đã duyệt đồ thị theo cách này.

*Nguồn: J. Erickson, "Algorithms", chương 8, ghi chú lịch sử về tìm kiếm theo chiều rộng.*
