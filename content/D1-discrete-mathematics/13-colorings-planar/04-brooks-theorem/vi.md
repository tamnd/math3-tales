---
title: Bớt được một màu
form: 2
quote: "Thùng vàng này đi qua nhiều đảo hơn cả tôi. Chỉ tội chưa ai mở nắp cho nó ra."
by: "Bác thợ sơn, nói với cô bán hàng ở cửa hàng sơn"
---

Cô bán hàng ở cửa hàng sơn khi nhận tiền thì đếm thật to, khi trả lại tiền thì đếm thật khẽ. Bảy giờ sáng, trên quầy của cô có bốn thùng, đỏ, trắng, xanh, vàng, và bác thợ sơn vừa trả tiền cả bốn. Thùng nào lúc bác quay lại vẫn chưa mở nắp thì cô nhận lại, chỉ trừ một xu tiền lau bụi. Từ mùa xuân đến giờ, thùng vàng đã được lau bụi mười một lần.

Việc hôm nay là xóm đảo nơi chính bác thợ sơn ở. Xóm có tám hòn đảo, không đảo nào có quá ba cây cầu. Theo quy tắc ở 13.2 thì bốn thùng là đủ, vì ba hàng xóm chặn được nhiều nhất ba thùng. Thường thì ba thùng cũng đủ, nhưng buổi sáng thì bác chưa biết được điều đó. Nếu đến chiều bác đứng trước một hòn đảo mà cả ba thùng đều bị chặn, thì cửa hàng cách đó cả giờ đi thuyền.

Vì thế bác cứ xoay đi xoay lại cái thùng vàng trên quầy. Có cách nào biết ngay bây giờ, khi chưa quét nhát chổi nào, rằng trả nó lại cũng không sao?

![Hình 1. Bác thợ sơn ở cửa hàng. Có cần thùng thứ tư không?](figs/01-vi.svg)

## Hòn đảo đến lượt quá muộn

"Bác cứ mang theo đi ạ," Oliver nói. "Lần trước bác phải dùng đến nó mà."

Đúng thế thật. Mười năm trước bác đã sơn chính tám hòn đảo này, theo thứ tự chữ cái, và lúc nào cũng lấy thùng đầu tiên còn dùng được. Tờ giấy cũ vẫn nằm trong túi bác. A đỏ, C trắng, E xanh, F đỏ, G trắng, K xanh, L đỏ. Chỉ còn lại M. Đảo M có cầu sang C, K và L, và ở đó bác gặp màu trắng, màu xanh và màu đỏ. Thế là phải mở thùng vàng chỉ vì một hòn đảo.

![Hình 2. Xóm đảo mười năm trước, sơn theo thứ tự chữ cái. Quanh đảo cuối cùng, M, là ba màu khác nhau.](figs/02-vi.svg)

Alice không nhìn M. Cô nhìn các hàng xóm của M. Ba thùng chỉ có thể bị chặn hết khi cả ba hàng xóm đều đã sơn, mà M thì phải đợi đến khi cả ba đã sơn xong. Giả sử còn một hàng xóm chưa sơn. Khi ấy nhiều nhất chỉ hai thùng bị chặn, và trong ba thùng vẫn còn một thùng dùng được.

Vậy điều ta mong là thế này: **khi đến lượt một đảo, vẫn còn ít nhất một hàng xóm của đảo ấy chưa sơn.** Được như thế thì không ai cần thùng vàng. Chỉ vướng ở đảo cuối cùng, vì nó không thể còn hàng xóm nào chưa sơn. Vậy đảo cuối cùng phải là đảo vốn có ít hơn ba cây cầu.

Bác thợ sơn ở đảo A, và A có hai cây cầu. Đằng nào thì bác cũng định xong việc ở đó, vì còn bữa tối.

## Từ xa về gần

Phần còn lại chỉ là chuyện thứ tự. Alice ghi bên mỗi đảo khoảng cách đến A, tức là số cầu ít nhất phải qua để đến đó, như ở 13.3. Bác thợ sơn bắt đầu từ đảo xa nhất. Rồi bác sơn các đảo khác từ xa về gần, và A là cuối cùng. Nếu hai đảo có cùng khoảng cách thì đảo nào trước cũng được, nên bác theo thứ tự chữ cái.

| Đảo và khoảng cách | Hàng xóm đã sơn | Còn chưa sơn | Thùng đầu tiên còn dùng được |
|---|---|---|---|
| F, $4$ | chưa có | G, K | đỏ |
| G, $3$ | F đỏ | K, L | trắng |
| K, $3$ | F đỏ, G trắng | M | xanh |
| L, $2$ | G trắng | E, M | đỏ |
| M, $2$ | K xanh, L đỏ | C | trắng |
| C, $1$ | M trắng | A, E | đỏ |
| E, $1$ | C đỏ, L đỏ | A | trắng |
| A, $0$ | C đỏ, E trắng | không còn | xanh |

Trong cột thứ ba lúc nào cũng có tên một đảo, trừ dòng cuối. Đó không phải chuyện may rủi. Một đảo có khoảng cách $4$ thì có một hàng xóm ở khoảng cách $3$, chính là đảo kế tiếp trên một đường ngắn nhất về nhà. Hàng xóm này gần A hơn, nên đến lượt sau, và lúc này còn chưa sơn. Với mọi khoảng cách từ $1$ trở lên đều như thế. Chỉ riêng A là không có đảo nào gần A hơn.

![Hình 3. Vẫn những đảo ấy, sơn từ xa về gần. Các số nhỏ là khoảng cách đến A. Ba thùng là đủ.](figs/03-vi.svg)

Với những bản đồ khác cũng làm được như thế. Gọi $\Delta$ là số cầu lớn nhất ở một đảo, như ở 13.2. Giả sử bản đồ liền một mảnh, và có một đảo ít hơn $\Delta$ cây cầu. Hãy sơn từ xa về gần, và để đảo này cuối cùng.

1. Mỗi đảo khác có nhiều nhất $\Delta$ hàng xóm, mà một trong số đó còn chưa sơn. Vậy nhiều nhất $\Delta-1$ thùng bị chặn.
2. Đảo cuối cùng có cả thảy nhiều nhất $\Delta-1$ hàng xóm. Vậy ở đó cũng nhiều nhất $\Delta-1$ thùng bị chặn.

Trong $\Delta$ thùng, lúc nào cũng còn một thùng dùng được. Ta bớt được một màu, và biết điều đó ngay tại quầy, trước khi sơn bất cứ thứ gì.

![Hình 4. Hai lý do. Bên trái, trên đường về nhà còn một hàng xóm chưa sơn. Bên phải là đảo cuối cùng, chỉ có hai cây cầu.](figs/04-vi.svg)

::: {.verse}
**Nhà mình sơn sau cùng**

| Bắt đầu từ đảo xa,
| Từng bước, sơn về nhà.
| Đảo kế trên đường ấy
| Chưa sơn, đợi ta qua.
|
| Ba hàng xóm, một đợi,
| Chỉ chặn được hai thùng.
| Nhà mình hai cầu nhỏ,
| Để dành sơn sau cùng.
:::

Thùng vàng ở lại cửa hàng. Cô bán hàng đếm trả bác tiền thùng ấy, thật khẽ.

## Khi không ai đứng cuối được

Tuần sau có hai việc nhỏ hơn. Việc thứ nhất là bốn hòn đảo đôi một nối với nhau. Đảo nào cũng có ba cây cầu, nên $\Delta$ bằng $3$, và không đảo nào ít hơn. Không đảo nào đứng cuối được. Mà ba thùng quả thật không đủ, vì bốn đảo đôi một nối với nhau thì cần bốn màu, như ở 13.1. Việc thứ hai là một vòng năm đảo. Đảo nào cũng có hai cây cầu, và hai thùng không đủ, vì vòng này lẻ. Cả hai việc, $\Delta$ thùng đều không đủ.

![Hình 5. Hai bản đồ mà đảo nào cũng có số cầu như nhau. Trên vòng, mỗi đảo có hai cây cầu mà phải cần ba màu. Bốn đảo bên phải, mỗi đảo có ba cây cầu mà phải cần bốn màu.](figs/05-vi.svg)

Từ đó Oliver rút ra một quy tắc. Hễ đảo nào cũng có số cầu như nhau thì phải mang theo thùng cuối. Giáo sư Abel ghé mua hộp véc-ni, nghe thế liền hỏi mượn bút chì. Ông vẽ lên giấy gói hàng mười hòn đảo: bên ngoài một vòng năm, bên trong một ngôi sao năm cánh, và từ mỗi đỉnh sao một cây cầu ra vòng ngoài. Đảo nào cũng có ba cây cầu. Lại thêm một bản đồ phải cần bốn thùng chăng?

Alice thử chọn một đảo cuối cùng. Cô lấy đảo số 1, có hàng xóm là 2, 5 và 6. Khi đến lượt đảo 1 thì cả ba đã sơn, và nếu chúng có ba màu khác nhau thì cô bị kẹt.

"Thế thì đừng để chúng khác nhau," Oliver nói. "Đảo 2 với đảo 5 không có cầu nối. Cứ sơn đỏ cả hai trước đã. Hai hàng xóm đỏ chỉ chặn một thùng thôi."

Đó chính là mẹo ở tám hòn đảo của 13.2, khi cả một hàng đảo màu đỏ mà chỉ chặn mỗi thùng đỏ. Alice làm tiếp theo ý ấy. Đảo 2 và đảo 5 đỏ. Tám đảo còn lại vẫn liền một mảnh, kể cả khi không được đi qua 2 và 5. Vì thế cô đếm lại số cầu về đảo 1, lần này không đi qua 2 và 5.

| Số cầu về đảo 1 | $3$ | $2$ | $1$ | $0$ |
|---|---|---|---|---|
| Các đảo | 3, 4, 7, 10 | 8, 9 | 6 | 1 |

Cô sơn theo thứ tự ấy, từ trái sang phải. Đảo nào cũng còn một hàng xóm chưa sơn trên đường về 1, còn chính đảo 1 thì có hai hàng xóm đỏ và một hàng xóm trắng.

![Hình 6. Mười hòn đảo với ba màu. Đảo 2 và đảo 5 được sơn trước nhất, đều màu đỏ. Số sau dấu hai chấm là khoảng cách đến đảo 1 khi không đi qua 2 và 5. Quanh đảo 1 ở trên cùng chỉ có hai màu.](figs/06-vi.svg)

Giờ cũng thấy được hai việc nhỏ kia hỏng ở chỗ nào. Ở bốn đảo, hai hàng xóm nào cũng có cầu nối, nên không thể có hai đảo cùng đỏ. Ở vòng năm thì sơn đỏ hai hàng xóm của đảo cuối được. Nhưng khi ấy chính hai đảo đỏ lại cắt rời đảo cuối. Từ hai đảo còn lại, đường nào về đảo cuối cũng phải qua một đảo đỏ, nên không còn thứ tự từ xa về gần nữa.

![Hình 7. Vòng năm đảo, hai hàng xóm của đảo cuối đã sơn đỏ. Hai đảo phía dưới chỉ còn có nhau, và đảo nào sơn sau thì gặp cả hai thùng đều bị chặn.](figs/07-vi.svg)

## Chỉ có hai ngoại lệ

Với mười hòn đảo của ta, như thế là đã chứng minh xong. Với mọi bản đồ liền một mảnh mà đảo nào cũng có số cầu như nhau, có làm được tương tự không? Năm 1941 Leonard Brooks chứng minh là được, trừ những bản đồ ta vừa gặp. Phần khó hơn này ta tạm tin.

**Nếu một bản đồ liền một mảnh không phải là vòng lẻ, và không phải là bản đồ mà mọi đảo đôi một nối với nhau, thì $\Delta$ màu là đủ.**

Các điều kiện này dễ đọc nhầm, nên bác thợ sơn nhờ viết hẳn lên một cái nắp thùng.

| Bản đồ | $\Delta$ | Số màu ít nhất | Cho ta thấy điều gì |
|---|---|---|---|
| Vòng năm đảo | $2$ | $3$ | nó là vòng lẻ |
| Bốn đảo đôi một nối với nhau | $3$ | $4$ | đảo nào cũng nối với mọi đảo khác |
| Tam giác có thêm một đảo nối vào | $3$ | $3$ | có vòng lẻ nằm trong bản đồ cũng không sao |
| Tam giác, và ở xa một dãy bốn đảo | $2$ | $3$ | bản đồ phải liền một mảnh |
| Vòng sáu đảo | $2$ | $2$ | vòng chẵn không phải là ngoại lệ |
| Các đỉnh và cạnh của hình lập phương | $3$ | $2$ | số màu ít nhất vẫn có thể nhỏ hơn $\Delta$ |

Bản đồ thứ tư cho thấy vì sao phải liền một mảnh. Hai đầu dãy chỉ có một cây cầu, nên riêng dãy ấy thì hai thùng là đủ. Nhưng điều đó chẳng giúp gì cho tam giác, vì không có cầu nào nối nó với dãy. Tam giác là vòng lẻ và cần ba thùng. Với bản đồ gồm nhiều mảnh rời, phải xem riêng từng mảnh.

Nhà trường cũng mừng. Giả sử có một trăm môn thi, và mỗi môn có học trò chung với nhiều nhất sáu môn khác. Khi ấy sáu buổi sáng là đủ, miễn là đủ phòng. Một vòng lẻ các môn thi chỉ cần ba buổi, nên ở đây không đáng ngại. Ngoại lệ duy nhất là khi có bảy môn mà hai môn nào cũng có học trò chung. Nếu chỉ dựa vào 13.2 thì phải giữ thêm một buổi sáng nữa để phòng xa.

## Con đường đã đi

![Hình 8. Từ thùng sơn thứ tư đến định lý có hai ngoại lệ.](figs/08-vi.svg)

Khi bác thợ sơn về đến nhà, dưới khe cửa có một lá thư. Trên bản đồ mới của thị trấn, mặt nước cũng sẽ được tô màu, mỗi vùng nước giữa các cây cầu một chén sơn xanh. Bản đồ thì ngày mai mới gửi đến. Hôm nay trong thư chỉ có hai con số, hai mươi hòn đảo và ba mươi cây cầu, cùng lời dặn rằng không cây cầu nào cắt cây cầu nào, và từ đâu cũng đi bộ được đến mọi nơi. "Thế thì mười hai chén," bác thợ sơn nói, rồi đi ngủ. Làm sao bác biết được?

## Bí mật toán học

> **Định lý Brooks:** cho $G$ là một đồ thị liên thông, tức là liền một mảnh, và $\Delta$ là bậc lớn nhất của nó. Nếu $G$ không phải là đồ thị đầy đủ (đỉnh nào cũng nối với mọi đỉnh khác) và không phải là chu trình có số đỉnh lẻ, thì
>
> $$\chi(G)\le\Delta$$
>
> **Trường hợp ta đã chứng minh:** $G$ liên thông, và có một đỉnh $r$ với $\deg(r)<\Delta$. Xếp các đỉnh sao cho khoảng cách đến $r$ không bao giờ tăng, với $r$ đứng cuối, rồi tô màu tham lam. Mỗi đỉnh $v\ne r$ có một đỉnh kề đứng sau nó, nên nhiều nhất $\Delta-1$ màu bị chặn. Tại $r$ có nhiều nhất $\deg(r)\le\Delta-1$ màu bị chặn. Vậy lần nào trong các màu $1,\dots,\Delta$ cũng còn một màu dùng được.
>
> **Phần tạm tin:** trường hợp mọi đỉnh có cùng bậc $\Delta$.
>
> **Hai ngoại lệ:** $\chi(K_n)=n=\Delta+1$ với đồ thị đầy đủ $K_n$, và $\chi(C_n)=3=\Delta+1$ với chu trình $C_n$ có $n$ lẻ.

Định lý không cho biết số màu ít nhất. Nó chỉ hạ chặn trên $\chi\le\Delta+1$ của 13.2 xuống một đơn vị. Với hình lập phương, nó nói "nhiều nhất là ba", trong khi hai màu đã đủ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàng xóm chưa sơn | Chưa sơn thì chưa chặn thùng nào | Nhiều nhất $\Delta-1$ màu bị chặn |
| Từ xa về gần | Bắt đầu ở đảo xa nhất, kết thúc ở nhà | Đảo nào cũng còn một hàng xóm chưa sơn |
| Đảo cuối có ít cầu | Cửa nhà của bác thợ sơn | Đến cuối vẫn bớt được một màu |
| Hai hàng xóm cùng đỏ | Hai đảo cộng lại chỉ chặn một thùng | Gỡ được khi mọi đảo có số cầu như nhau |
| Hai ngoại lệ | Vòng năm đảo và bốn đảo đôi một nối với nhau | Biết khi nào cần thùng dự phòng |
| Liền một mảnh | Tam giác, và một dãy đảo ở xa | Xem riêng từng mảnh |

## Thử nghĩ xem

1. Một dãy tám đảo có bảy cây cầu. Từ một đầu dãy có thêm một cây cầu sang một đảo của một vòng bảy đảo. Bản đồ liền một mảnh. Định lý Brooks hứa bao nhiêu thùng, và có thể dùng ít hơn không?
2. "Bốn đảo đôi một nối với nhau cần bốn màu. Vậy bản đồ nào chứa bốn đảo ấy cũng cần ít nhất bốn màu, và Brooks sai khi $\Delta$ bằng $3$." Trong câu này chỗ nào đúng, chỗ nào không?
3. Hãy sơn vòng sáu đảo từ xa về gần, đảo cuối cùng tùy bạn chọn, mỗi lần lấy thùng đầu tiên còn dùng được. Bạn mở mấy thùng? Vì sao truyện này không hứa trước là hai?

::: {.answers}
**Lời giải.** 1. Đảo ở chỗ dãy gặp vòng có ba cây cầu, nên $\Delta=3$, và bản đồ không phải là một vòng, cũng không phải là đồ thị đầy đủ. Brooks hứa ba thùng. Hai thùng thì không đủ, vì vòng bảy là vòng lẻ. 2. Đúng là bản đồ như thế cần bốn màu. Nhưng nếu $\Delta$ bằng $3$ thì mỗi đảo trong bốn đảo đã dùng hết ba cây cầu của mình trong nhóm, và không còn cây cầu nào đi ra ngoài. Vậy khi bản đồ liền một mảnh, bốn đảo ấy là cả bản đồ, và đó chính là ngoại lệ. 3. Gọi đảo cuối cùng là 6 và đánh số vòng từ 1 đến 6, khi ấy 3 là đảo xa nhất. Thứ tự là 3, rồi 2 và 4, rồi 1 và 5, rồi 6: đỏ, trắng, trắng, đỏ, đỏ, trắng. Như thế là hai thùng. Nhưng ở đây đảo nào cũng có hai cây cầu, nên không có đảo cuối nào ít hơn $\Delta$ cây cầu, và chứng minh của ta không nói được gì về bản đồ này.
:::

## Ghi chú lịch sử

**Cậu sinh viên và lỗi in.** Định lý này là của Leonard Brooks, sinh năm 1916, học ở Cambridge. Ông quen bạn mình là Cedric Smith ngay ngày đầu tiên, vì một lỗi in trong thời khóa biểu đã đưa cả hai đến một bài giảng quá sức hai người. Cùng với Arthur Stone và William Tutte, chẳng bao lâu họ thành một nhóm bốn người, và một số công trình của nhóm được in dưới tên một quý cô do họ nghĩ ra, Blanche Descartes. Bài báo về tô màu chỉ dài bốn trang. Tòa soạn nhận bài tháng 11 năm 1940, giữa thời chiến, và in năm 1941. Về sau Brooks làm thanh tra thuế ở London.

*Nguồn: M. Stiebitz, T. Schweser và B. Toft, "Brooks' Theorem", phần cuối sách có ghi chép về cuộc đời Brooks, TU Ilmenau; "Smith, C. A. B.", squaring.net.*
