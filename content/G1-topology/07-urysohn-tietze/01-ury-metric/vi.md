---
title: Vùng biển giữa đen và trắng
form: 2
quote: "Đen tôi không chê, trắng tôi cũng không chê. Tôi chỉ phàn nàn về chỗ hai bên gặp nhau."
by: "Vị khách, viết giấy cho đỡ phải leo thang"
---

Khách lại gửi trả tấm bản đồ, lần này là lần thứ hai. Trên bản đồ có hai hòn đảo giữa một vùng biển chưa tô, một hòn đen như than, một hòn trắng như phấn, kèm mẩu giấy ghim ở góc: *Vẫn còn chỗ gợn.* Bác Victor ngậm cây cọ, đọc mẩu giấy. Bản đồ nào của Topolia cũng do bác vẽ, và bác vẽ trên tầng cao nhất của một ngôi nhà cổ, phải leo một trăm linh bốn bậc thang mới tới. Ai lên đến nơi để phàn nàn thì cũng hết hơi mà phàn nàn, nên phần lớn khách chọn cách viết giấy.

Đơn đặt hàng nghe qua tưởng dễ. Vùng biển phải có đủ các màu xám từ đen đến trắng. Một ngón tay đi trên bản đồ không được gặp chỗ gợn nào, tức là chỗ màu đổi đột ngột, dù ở ngoài khơi hay ở bờ đảo. Oliver giải xong khi còn chưa kịp ngồi xuống. Cậu pha một màu xám thật vừa, nửa đen nửa trắng, rồi quét kín cả mặt biển.

Phải tô biển thế nào để không ngón tay nào tìm ra chỗ gợn?

## Ngón tay trên bản đồ

Giáo sư Abel đánh số cho màu. Đen là $0$, trắng là $1$, các màu xám là những số ở giữa, càng nhạt thì số càng lớn. Số ấy gọi là **sắc độ**. Bác Victor đặt ngón tay lên đảo đen, đưa chầm chậm sang phải và đọc to: $0$, rồi $0$, rồi $0$, đến bờ đảo thì bỗng $\frac12$. Trên biển vẫn là $\frac12$. Vừa chạm bờ đảo trắng, sắc độ nhảy lên $1$. Tấm bản đồ gửi về có một chỗ gợn, qua tay Oliver thành hai.

![Hình 1. Tấm bản đồ với màu xám của Oliver, và bên dưới là sắc độ mà ngón tay đọc được trên đường đi.](figs/01-vi.svg)

Cậu chưa chịu thua. Cậu bảo cứ quét mười màu xám thành mười dải thì mỗi bước nhảy chỉ còn bé tí. Bé thật, nhưng có tới mười một bước.

Thứ khách đòi thì toán học đã có sẵn tên gọi. Một bức tranh là **liên tục** nếu những chỗ gần nhau có sắc độ gần nhau, và có thể nói cho thật chính xác. Bạn hãy chỉ vào một chỗ bất kỳ, rồi cho biết sắc độ được phép đổi bao nhiêu, chẳng hạn $\frac1{100}$. Khi ấy quanh chỗ đó, về mọi phía, phải có một vùng nhỏ mà trong đó sắc độ đổi ít hơn thế. Người học toán gọi vùng ấy là một **lân cận** của chỗ đó. Vùng ấy nhỏ xíu cũng được, nhưng phải có. Ở bờ đảo đen trên bản đồ của Oliver thì không có vùng nào như vậy. Bạn vẽ nhỏ đến đâu, sắc độ trong đó vẫn đổi tới $\frac12$.

Vậy thứ bác Victor tìm là một hàm, tức một quy tắc gán cho mỗi chỗ $x$ trên bản đồ một số $f(x)$ từ $0$ đến $1$. Hàm phải bằng $0$ trên cả hòn đảo đen, bằng $1$ trên cả hòn đảo trắng, và liên tục ở khắp nơi, kể cả ở hai bờ đảo.

## Dấu chân mèo

Trong lúc mọi người bàn bạc, Euclid, con mèo đen, giẫm vào khay màu đen. Chẳng ai thấy, vì trên người nó thì màu ấy có lộ ra đâu. Nó đi thẳng qua bản đồ, từ đảo đen sang đảo trắng, dấu chân sau nhạt hơn dấu chân trước một chút. Suốt mặt biển, vệt dấu chân không gợn chỗ nào. Alice đang vẽ hai hòn đảo vào sổ. Cô đặt bút xuống và hỏi mượn một chiếc thước.

Ở Topolia không ai có thước. Chiếc này Oliver mang từ nhà đi, vẫn nằm trong túi quần. Đo ra thì cứ mỗi xentimét, dấu chân lại phai mất một phần mười sáu màu đen:

| Cách bờ đảo đen | 0 cm | 4 cm | 8 cm | 12 cm |
|---|---:|---:|---:|---:|
| Sắc độ của dấu chân | 0 | 1/4 | 1/2 | 3/4 |

Đến xentimét thứ $12$ thì gặp bờ đảo trắng. Dấu chân cuối cùng ở $\frac34$, hòn đảo ở $1$, và chỗ gợn lại hiện ra.

![Hình 2. Vệt dấu chân phai rất đều, nhưng tới bờ đảo trắng thì sắc độ mới là 3/4.](figs/02-vi.svg)

Giá mỗi xentimét phai một phần mười hai thì dấu chân tới bờ vừa kịp trắng. Nhưng con số ấy chỉ hợp với eo biển này. Gặp eo biển rộng ba xentimét, cũng cái chân ấy tới bờ trắng khi sắc độ mới là $\frac14$, và lát nữa sẽ có một vùng biển hẹp đến mức con số nào cũng hỏng. Màu trên chân mèo cho biết mèo đã đi bao xa, chứ không cho biết còn phải đi bao xa nữa.

## Hai khoảng cách

Thế là Alice đo cả hai. Gọi đảo đen là $A$, đảo trắng là $B$. **Khoảng cách** $d(x,A)$ từ một chỗ $x$ đến một hòn đảo là độ dài con đường ngắn nhất tới đó, còn ở ngay trên đảo thì bằng $0$. Bác Victor đặt bốn chiếc thuyền giấy lên biển và đánh số. Thuyền nào cũng có hai khoảng cách. Chẳng hạn thuyền 2 cách đảo đen $4$ xentimét, cách đảo trắng $8$ xentimét. Trong $12$ xentimét ấy, phần về phía đen là $4$, tức một phần ba, nên nước chỗ thuyền có sắc độ $\frac13$. Các thuyền 1, 3 và 4 cũng tính như vậy, và cả bản đồ chỉ cần một công thức:

$$f(x)=\frac{d(x,A)}{d(x,A)+d(x,B)}.$$

| Thuyền | Đến đảo đen | Đến đảo trắng | Sắc độ |
|---|---:|---:|---:|
| 1 | 2,2 cm | 14,7 cm | 0,13 |
| 2 | 4 cm | 8 cm | 0,33 |
| 3 | 7,8 cm | 5,9 cm | 0,57 |
| 4 | 11,6 cm | 2,7 cm | 0,81 |

![Hình 3. Bốn con thuyền và hai khoảng cách của mỗi thuyền. Đường tới điểm gần nhất trên bờ mới là đường được tính.](figs/03-vi.svg)

Trên đảo đen, số ở tử là $0$, nên sắc độ là $0$. Trên đảo trắng, $d(x,B)$ bằng $0$, tử và mẫu bằng nhau, nên sắc độ là $1$. Bác Victor tô đến tận chiều tối. Vịnh hay mũi đất đều không làm khó được bác, vì công thức chỉ cần biết bờ cách bao xa.

![Hình 4. Vùng biển đã tô xong. Bên dưới là sắc độ dọc theo đúng con đường của Hình 1.](figs/04-vi.svg)

Công thức còn cho ra một vùng biển chẳng ai ngờ tới. Tít ngoài xa, cách đảo đen một nghìn xentimét và cách đảo trắng một nghìn không trăm mười, sắc độ là $0{,}498$. Từ đó nhìn về, hai hòn đảo xa gần như nhau. Vậy đại dương nơi cuối trời có màu xám vừa, và lọ màu của Oliver không đến nỗi bỏ phí.

## Vì sao không còn chỗ gợn

Ngón tay dời đi một xentimét thì khoảng cách từ ngón tay đến một hòn đảo đổi nhiều nhất một xentimét. Thử giả sử sau bước ấy hòn đảo gần hơn tới ba xentimét. Khi đó ta cứ bước một xentimét rồi đi tiếp từ chỗ mới, cả đoạn đường lại ngắn hơn con đường ngắn nhất lúc đầu. Không thể như vậy được.

Một bước tệ nhất thì làm sắc độ đổi đến đâu? Đó là bước đi thẳng ra xa đảo đen và thẳng về phía đảo trắng. Với thuyền 2, hai khoảng cách $4$ và $8$ thành $5$ và $7$. Tổng vẫn là $12$, còn sắc độ đi từ $\frac4{12}$ lên $\frac5{12}$. Ở chỗ ấy, một bước dài $t$ làm sắc độ đổi nhiều nhất $\frac t{12}$, còn ở một chỗ bất kỳ thì nhiều nhất là

$$\frac t{d(x,A)+d(x,B)}.$$

Trên bản đồ này, tổng ấy không chỗ nào nhỏ hơn $12$. Đi từ đảo đen đến thuyền rồi đi tiếp sang đảo trắng là đi từ đảo này sang đảo kia, mà eo biển rộng $12$ xentimét. Vậy một bước dài một milimét chỉ làm sắc độ đổi nhiều nhất $\frac1{120}$. Khách cho phép $\frac1{100}$ ư? Thì ở chỗ nào cũng chỉ cần chừa ra một milimét, ngoài khơi cũng vậy, ở bờ đảo cũng vậy.

::: {.verse}
**Hỏi người lái đò**

| Đêm khuya hỏi bác lái đò:
| "Nước quanh thuyền bác màu tro thế nào?"
| Bác đo hai ngả, gật chào:
| "Bốn sang bờ tối, tám vào bờ xa.
| Ba phần có một thôi mà.
| Hỏi chi mặt nước, hỏi ra hai bờ!"
:::

## Hòn đảo mất bờ

Tất cả đều trông vào một điều: tổng ở dưới mẫu không bao giờ được bằng $0$. Oliver muốn tận mắt thấy tổng ấy bằng $0$. Cậu xin bác Victor một eo biển hẹp, rồi hẹp hơn nữa, cuối cùng cậu đẩy đảo trắng sát vào đảo đen cho đến khi chạm nhau. Hai đảo không được có điểm chung, nên cậu bỏ đường bờ của đảo đen đi. Đất trên đảo còn nguyên, chỉ mất một đường mảnh ở ngoài rìa.

Bây giờ hãy nhìn chỗ hai đảo chạm nhau. Chỗ ấy thuộc đảo trắng, nên sắc độ phải là $1$. Nhưng đảo đen đến gần chỗ ấy bao nhiêu cũng được. Bây giờ không còn con đường nào là ngắn nhất, nên ta lấy con số mà các độ dài cứ giảm dần tới. Số ấy là $0$, và công thức cho ra $\frac00$. Đừng trách công thức. Ngay bên trái chỗ ấy, nhìn gần đến đâu cũng toàn đen, mà trên đời không có thứ màu nào đi từ $0$ lên $1$ mà không cần chút chỗ nào.

![Hình 5. Bên trái, đảo đen mất bờ và chạm vào đảo trắng. Bên phải, hai tập đóng cứ gần nhau mãi mà không bao giờ chạm.](figs/05-vi.svg)

Một tập là **đóng** nếu chỗ nào mà các điểm của tập đến gần bao nhiêu cũng được thì chỗ ấy cũng thuộc tập. Tập đóng có đủ bờ. Nếu một chỗ có cả hai khoảng cách đều bằng $0$ thì chỗ ấy thuộc cả hai hòn đảo đóng, mà điều đó không thể xảy ra, vì hai đảo không có điểm chung. Vậy cần đúng hai điều kiện: hai hòn đảo là tập đóng, và chúng không gặp nhau.

Có cần thêm một eo biển rộng ít nhất chừng nào đó không? Phần bên phải của Hình 5 cho thấy là không. Một con đường thẳng chạy mãi về bên phải, và một bờ biển ở phía trên sà xuống dần: đi được $x$ kilômét thì bờ biển chỉ còn cao hơn con đường $\frac1x$ kilômét. Sau $10$ kilômét, khoảng hở nhiều nhất là $0{,}1$, sau một nghìn kilômét nhiều nhất là $0{,}001$, và không bao giờ khép lại. Con đường màu đen, bờ biển màu trắng, ở giữa thì tổng hai khoảng cách rất nhỏ nhưng không chỗ nào bằng $0$. Bức tranh dốc dần lên, và không cái chân mèo nào phai màu đều đều mà vẽ nổi. Ngón tay phải bước ngắn dần đi, nhưng quanh chỗ nào cũng vẫn còn một vùng nhỏ để bước.

## Đọc màu từ đường viền

Cuối buổi, bác Victor làm một việc quen tay của nghề mình. Bác vẽ một đường viền mảnh qua tất cả những chỗ có sắc độ $\frac12$, một đường qua những chỗ $\frac14$, một đường qua những chỗ $\frac34$. Bản đồ thời tiết có những đường như thế cho nhiệt độ, bản đồ leo núi thì có cho độ cao.

Gọi $U_{1/4}$ là tập tất cả những chỗ có sắc độ nhỏ hơn $\frac14$, tức là đậm hơn màu $\frac14$. Đó là hòn đảo đen cùng một vành nước sẫm bao quanh. Quanh mỗi chỗ của $U_{1/4}$ đều có một vùng nhỏ mà ở đó sắc độ vẫn còn nhỏ hơn $\frac14$, vì bức tranh liên tục. Một tập như thế, quanh mỗi chỗ của tập đều có một vùng nhỏ nằm trọn trong tập, gọi là tập **mở**. Trong hình, tập mở có viền nét đứt, vì mép không thuộc về tập. Đảo đen nằm trong $U_{1/4}$, tập này nằm trong $U_{1/2}$, và tập ấy lại nằm trong $U_{3/4}$.

![Hình 6. Ba đường viền 1/4, 1/2 và 3/4. Về phía đảo đen của mỗi đường nét đứt, sắc độ ở mọi chỗ đều nhỏ hơn số của đường ấy.](figs/06-vi.svg)

| Thuyền | Trong $U_{1/4}$? | Trong $U_{1/2}$? | Trong $U_{3/4}$? | Vậy sắc độ là |
|---|---|---|---|---|
| 1 | có | có | có | nhỏ hơn 1/4 |
| 2 | không | có | có | từ 1/4 đến dưới 1/2 |
| 3 | không | không | có | từ 1/2 đến dưới 3/4 |
| 4 | không | không | không | 3/4 trở lên |

Mới ba đường viền đã cho biết màu ở trong khoảng một phần tư nào. Nếu có một đường viền cho mỗi số thì chẳng cần đến màu nữa. Đường viền nào mang số lớn hơn sắc độ thì ôm lấy chỗ ấy, những đường viền khác thì không.

Quy tắc hai khoảng cách không chỉ dùng cho màu. Giả sử một trạm báo $10$ độ, một trạm khác báo $22$ độ, và quãng giữa không ai biết gì. Một ngôi làng nằm ở vị trí như thuyền 2, tức một phần ba quãng đường, thì có thể đoán là $14$ độ. Có nhiều trạm hơn, người ta vẫn tính theo lối ấy: trạm gần được tính nhiều, trạm xa được tính ít.

## Con đường đã đi

![Hình 7. Con đường từ một màu xám phẳng lì đến những đường viền.](figs/07-vi.svg)

::: {.verse}
**Dấu chân mèo**

| Mèo đen in dấu qua tranh,
| Dấu in một dãy mỏng manh nhạt dần.
| Biết mình đã bước bao lần,
| Đâu hay bờ trắng còn gần hay xa.
| Muốn tô cho khéo, chúng ta
| Quãng đi, quãng tới, đo ra cả đôi.
| Đất liền chẳng gợn một nơi,
| Biển khơi cũng mượt, khách thôi phàn nàn.
:::

Lần này khách giữ tấm bản đồ lại. Tối đến, giáo sư Abel lau sạch chiếc thước, nhưng không trả cho Oliver. Ông cất thước vào ngăn kéo, vặn khóa, rồi bỏ chìa vào túi áo gi lê. "Ngày mai ta tô mà không có thước," ông nói. Bác Victor nhìn tấm bản đồ. Khoảng cách đã làm ra màu, rồi màu làm ra đường viền. Nhưng nếu không ai đo được thì lấy đâu ra khoảng cách. Có thể nào bắt đầu từ đầu bên kia, từ những đường viền không?

## Bí mật toán học

> **Hai tập đóng trong một không gian metric.** Cho $X$ là một không gian có khoảng cách $d$, cho $A$ và $B$ là hai tập đóng khác rỗng, không có điểm chung. Khi đó hàm
>
> $$f(x)=\frac{d(x,A)}{d(x,A)+d(x,B)}$$
>
> liên tục từ $X$ vào $[0,1]$. Hàm bằng $0$ ở đúng các điểm của $A$ và bằng $1$ ở đúng các điểm của $B$. Với mỗi $r$ thỏa mãn $0<r\le1$, tập $U_r=\{x:f(x)<r\}$ là mở và chứa $A$, và nếu $r<s$ thì $\overline{U_r}\subseteq U_s$.

Cách đọc các ký hiệu. $[0,1]$ là tập tất cả các số từ $0$ đến $1$, kể cả hai đầu. $d(x,A)$ là số lớn nhất không vượt quá khoảng cách nào từ $x$ đến một điểm của $A$. Với một hòn đảo đóng trên giấy, đó là độ dài con đường ngắn nhất. Dấu ngoặc nhọn gom tất cả những $x$ thỏa mãn điều kiện viết sau dấu hai chấm. Dấu gạch trên đầu một tập, $\overline{U_r}$, chỉ **bao đóng** của tập ấy: chính tập đó cùng với mọi chỗ mà các điểm của tập đến gần bao nhiêu cũng được. Dấu $\subseteq$ nói rằng tập bên trái nằm trong tập bên phải, hoặc bằng tập ấy. Câu cuối cùng đúng vì các điểm của $\overline{U_r}$ có sắc độ nhiều nhất là $r$, mà $r$ nhỏ hơn $s$. Nếu một trong hai tập là rỗng thì chẳng cần công thức nào: cứ tô tất cả bằng màu của tập kia.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Liên tục: chỗ gần nhau thì sắc độ gần nhau | Ngón tay không gặp chỗ gợn nào | Nói chính xác "không gợn" nghĩa là gì |
| $d(x,A)$, khoảng cách đến một tập | Con thuyền và điểm gần nhất trên bờ | Đổi nhiều nhất bằng độ dài của bước đi |
| Tỉ lệ $\frac{d(x,A)}{d(x,A)+d(x,B)}$ | Một phần ba của thuyền 2 | Bức tranh đen trên $A$, trắng trên $B$ |
| $A$ và $B$ đóng, không có điểm chung | Hòn đảo mất bờ | Tổng hai khoảng cách không bao giờ bằng $0$ |
| Các tập $U_r$, sắc độ nhỏ hơn $r$ | Những đường viền có ghi số | Đọc lại bức tranh từ các đường viền |

## Thử nghĩ xem

1. Một con thuyền cách đảo đen $6$ xentimét và cách đảo trắng $18$ xentimét. Sắc độ ở đó là bao nhiêu? Những con thuyền có sắc độ $\frac12$ nằm ở đâu?
2. Bây giờ hai hòn đảo chỉ là hai điểm trên một đường thẳng, $A$ ở $0$ và $B$ ở $1$. Chỗ $x$ nằm giữa hai điểm có sắc độ nào? Chỗ $-1$ có sắc độ nào?
3. Đảo đen là đoạn từ $0$ đến $1$ nhưng thiếu đầu bên phải, đảo trắng là đoạn từ $1$ đến $2$ có đủ hai đầu. Vì sao không có bức tranh liên tục nào, dù tô kiểu gì, bằng $0$ trên đảo thứ nhất và bằng $1$ trên đảo thứ hai?

::: {.answers}
**Lời giải.**

1. Sắc độ là $\frac6{24}=\frac14$. Con thuyền có sắc độ $\frac12$ thì cách đều hai hòn đảo.
2. Ở giữa, hai khoảng cách là $x$ và $1-x$, tổng bằng $1$, nên sắc độ là chính $x$. Ở $-1$, hai khoảng cách là $1$ và $2$, nên sắc độ là $\frac13$. Vùng biển phía sau lưng đảo đen cũng nhạt dần.
3. Chỗ $1$ thuộc đảo trắng, nên sắc độ phải là $1$. Trong vùng nào quanh chỗ ấy, dù nhỏ đến đâu, cũng có những chỗ nằm ngay bên trái $1$, và những chỗ ấy đen. Vậy trong vùng nào sắc độ cũng đổi tới $1$, và bức tranh không liên tục.
:::

## Ghi chú lịch sử

**Vị thuyền trưởng và những đường kẻ.** Tháng 9 năm 1699, nhà thiên văn Edmond Halley ra khơi để khảo sát các bờ của Đại Tây Dương, một năm sau thì trở về. Kim la bàn không chỉ đúng hướng bắc, và độ lệch ở mỗi nơi một khác. Halley cho in những tấm hải đồ về độ lệch ấy của la bàn. Đó là những hải đồ đầu tiên có vẽ đường nối các chỗ có độ lệch bằng nhau. Người đi biển tìm ra đường của mình rồi đọc con số ghi trên đó. Những đường viền $\frac14$, $\frac12$ và $\frac34$ của bác Victor cũng là loại đường ấy, chỉ khác là chúng mang một sắc độ xám.

*Nguồn: J J O'Connor và E F Robertson, Edmond Halley, MacTutor History of Mathematics Archive, Đại học St Andrews, mathshistory.st-andrews.ac.uk.*
