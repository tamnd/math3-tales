---
title: Lúc nào cũng còn chỗ cho một đường viền
form: 2
quote: "Cách nhau bao xa thì tôi biết rõ lắm. Có ai thèm hỏi đâu."
by: "Chiếc thước, qua lỗ khóa ngăn kéo"
---

Việc đầu tiên Oliver làm là giật thử ngăn kéo. Ngăn kéo khóa. Chìa khóa nằm trong túi áo gi lê của giáo sư Abel, còn ông thì ngồi uống trà bên cửa sổ, như đã quên cả chìa lẫn thước. Trên bàn là một tấm bản đồ mới: một hòn đảo đen ở giữa biển, và đất trắng bao quanh cả vùng biển. Cạnh đó bác Victor đặt một chồng phim trong, loại mỏng bác hay dùng để vẽ thử. Giáo sư chỉ ra một luật chơi. Với hai hình trên bản đồ, được phép nói hình này nằm trong hình kia. Không ai được nói chúng cách nhau bao xa.

Không ai biết xa gần thế nào thì làm sao tô được đủ các màu xám từ đen đến trắng?

## Tờ phim đầu tiên

Hôm qua, màu xám sinh ra từ khoảng cách. Đến cuối buổi, bác Victor vẽ đường viền quanh những chỗ có sắc độ nhỏ hơn $\frac14$, nhỏ hơn $\frac12$, nhỏ hơn $\frac34$, và chỉ nhìn các đường viền cũng đọc lại được bức tranh. Hôm nay bác muốn bắt đầu từ chính những đường viền ấy. Bác đặt một tờ phim lên bản đồ rồi vẽ tay một đường vòng quanh đảo đen, không chạm bờ đen, cũng không chạm bờ trắng. "Một nửa đây," bác nói, và ghi lên đó số $\frac12$.

Một nửa của cái gì? Chẳng của thứ gì đo được. Đó là đường đầu tiên nằm giữa đen và trắng, con số chỉ nói có vậy.

Ta cần lại hai từ của hôm qua. Một tập là **mở** nếu quanh chỗ nào của tập cũng có một vùng nhỏ nằm trọn trong tập. Một tập là **đóng** nếu chỗ nào mà các điểm của tập đến gần bao nhiêu cũng được thì chỗ ấy cũng thuộc tập. Những chỗ ở bên trong đường vẽ của bác Victor, không kể chính đường ấy, làm thành một tập mở, ta gọi là $U_{1/2}$. Đường viền là mép của tập. Lấy tập ấy cùng với mép thì được **bao đóng** của tập, viết là $\overline{U_{1/2}}$. Đảo đen là tập đóng, vùng đất trắng cũng vậy. Cả tấm bản đồ bỏ vùng đất trắng đi là tập mở. Đó là tất cả những chỗ còn chưa tới màu trắng, mà màu trắng mang số $1$, nên bác Victor gọi tập ấy là $U_1$.

![Hình 1. Tờ phim đầu tiên trên tấm bản đồ mới. Mép vẽ liền nét thuộc về tập, mép vẽ nét đứt thì không.](figs/01-vi.svg)

Vậy đảo đen nằm trong $U_{1/2}$, còn $U_{1/2}$ kể cả mép nằm trong $U_1$. Hai bên đường viền đều còn chỗ. Còn bao nhiêu thì không ai được hỏi.

## Chỗ trống từ đâu mà có

Bác Victor vẽ được vì bác nhìn thấy mặt biển. Alice hỏi, nếu gặp một thế giới không ai nhìn thấy được thì bác làm sao. Ở đó, phải có ai hứa trước rằng sẽ còn chỗ, và lời hứa ấy có tên. Một không gian là **chuẩn tắc** nếu mỗi điểm riêng lẻ là một tập đóng, và nếu hai tập đóng bất kỳ không có điểm chung luôn nằm trong hai tập mở cũng không có điểm chung. Mặt giấy của tấm bản đồ là chuẩn tắc, và không gian nào có khoảng cách cũng vậy. Nhưng lời hứa thì phát biểu được mà không cần đến khoảng cách.

Lời hứa ấy cho đúng cái bước mà bác Victor cần. Lấy một tập đóng $F$ nằm trong một tập mở $W$. Quanh mỗi chỗ của $W$ có một vùng nhỏ nằm trọn trong $W$, nên phần nằm ngoài $W$ không đến gần tùy ý một chỗ nào của $W$. Vậy phần nằm ngoài $W$ là tập đóng. Phần ấy cũng không có điểm chung với $F$. Vậy có một tập mở $V$ bao quanh $F$ và một tập mở $O$ bao quanh phần nằm ngoài $W$, mà $V$ và $O$ không có điểm chung. Liệu $V$, kể cả mép, có vươn tới một chỗ nào ngoài $W$ không? Không, vì chỗ ấy nằm trong $O$, và quanh đó có một vùng nhỏ không chứa điểm nào của $V$. Thế nên

$$F\subseteq V\subseteq\overline V\subseteq W.$$

Dấu $\subseteq$ nghĩa là tập bên trái nằm trong tập bên phải. Nói thành lời: giữa một tập đóng và một tập mở bao quanh, lúc nào cũng còn chỗ cho một đường viền nữa, tính cả mép. (Nếu $F$ vừa đóng vừa mở thì đường viền mới có thể lại chính là $F$. Nhưng một tập như thế không có mép nào cả.)

![Hình 2. Bước vẽ. Tập đóng F nằm trong tập mở W, và đường viền mới V lọt vào giữa, vì V và O không có điểm chung. Đường chấm là mép của O.](figs/02-vi.svg)

## Chồng phim dày lên

Một đường trên mặt biển tạo ra hai khe, một khe giữa đảo đen và đường ấy, một khe giữa đường ấy và đất trắng. Khe nào cũng vẽ thêm được. Ở khe trong, tập đóng là đảo đen, tập mở bao quanh là $U_{1/2}$, và đường viền mới mang số $\frac14$. Ở khe ngoài, tập đóng là $\overline{U_{1/2}}$, tập mở là $U_1$, và đường viền mới mang số $\frac34$. Bây giờ có bốn khe, và lượt thứ ba lấp chúng bằng $\frac18$, $\frac38$, $\frac58$ và $\frac78$. Số mới nào cũng nằm chính giữa hai số bên cạnh.

![Hình 3. Chồng phim trước lượt đầu tiên và sau các lượt 1, 2, 3. Đường viền mới của mỗi lượt có màu cam.](figs/03-vi.svg)

| Lượt | Số mới | Số tờ mới | Tất cả số tờ, kể cả $U_1$ | Hai số cạnh nhau hơn kém |
|---|---|---:|---:|---:|
| 1 | 1/2 | 1 | 2 | 1/2 |
| 2 | 1/4, 3/4 | 2 | 4 | 1/4 |
| 3 | 1/8, 3/8, 5/8, 7/8 | 4 | 8 | 1/8 |
| 8 | các số lẻ trên 256 | 128 | 256 | 1/256 |

Sau lượt nào, chồng phim cũng tuân theo một luật: nếu $r<s$ thì $\overline{U_r}\subseteq U_s$. Tập mang số nhỏ nằm trong tập mang số lớn, kể cả mép.

Oliver không tin mấy chữ "lúc nào cũng". "Chưa tới lượt thứ mười là hết chỗ," cậu nói, và cược một cái bánh. Cậu mang tới một dải giấy kẻ ô, trên đó đường viền chỉ được chạy theo $99$ vạch in sẵn giữa đầu đen và đầu trắng. Sáu lượt cần $63$ đường viền, vẫn vừa. Bảy lượt cần tới $127$, thế là không đủ vạch.

Bác Victor trả bánh. Nhưng dải giấy chỉ có chỗ ở các vạch, còn mặt biển thì đâu cũng có chỗ. Trong một không gian chuẩn tắc, lời hứa vẫn giữ với khe hẹp nhất y như với khe rộng nhất, nên không có lượt nào là lượt cuối.

::: {.verse}
**Thêm một đường nữa**

| Kẻ vào giữa một đường thôi,
| Một khe đã hóa ra đôi, lạ đời.
| Hai khe, kẻ tiếp cho tôi,
| Thành ra bốn chỗ, kẻ rồi tám khe.
| Việc này chẳng hết, ai dè,
| Nhưng khe cứ hẹp, màu nhòe vào nhau.
:::

## Từ đường viền đến màu

Sau ba lượt, bác Victor tô thử một bản. Mỗi chỗ nhận số nhỏ nhất trong các đường viền ôm lấy chỗ ấy, còn chỗ nào nằm ngoài mọi đường viền thì nhận số $1$. Được tám màu xám, tính cả trắng, và giữa hai màu cạnh nhau, chỗ gợn cao $\frac18$. Ngay hòn đảo cũng mới là $\frac18$, còn hơi nhạt. Sau năm lượt có $32$ màu xám, và hòn đảo đã xuống $\frac1{32}$. Sau tám lượt, hai màu cạnh nhau chỉ hơn kém $\frac1{256}$. Nhiều bức ảnh trên màn hình được lưu với đúng $256$ màu xám từ đen đến trắng, và ở đó khó mà thấy chỗ gợn giữa hai màu cạnh nhau.

![Hình 4. Cũng tấm bản đồ ấy, tô sau 1, 2, 3 và 5 lượt.](figs/04-vi.svg)

Ngón tay của khách tinh hơn con mắt. Muốn chiều ngón tay ấy thì phải dùng tất cả các lượt cùng một lúc. Mọi người đang nói đến đó thì một con bọ rùa từ ban công bò vào, đậu xuống mặt biển. Alice hỏi từng tờ phim mới xem đường viền có ôm con bọ rùa không.

| Lượt | Đường viền | Bọ rùa ở trong? | Vậy sắc độ nằm giữa |
|---:|---:|---|---|
| 1 | 1/2 | có | 0 và 1/2 |
| 2 | 1/4 | không | 1/4 và 1/2 |
| 3 | 3/8 | có | 1/4 và 3/8 |
| 4 | 5/16 | không | 5/16 và 3/8 |
| 5 | 11/32 | có | 5/16 và 11/32 |

Qua mỗi lượt, đoạn vừa rồi chỉ còn lại một nửa. Giả sử các câu trả lời cứ thế mãi, có rồi không, có rồi không. Khi ấy có đúng một số nằm trong tất cả các đoạn, là số $\frac13$. Không tờ phim nào mang số ấy. Mẫu của các số trên phim là $2$, $4$, $8$, $16$ và cứ thế nhân đôi. Nếu $\frac13$ bằng $\frac k{16}$ thì $16$ phải bằng ba lần $k$, mà không số nào trong dãy ấy là ba lần một số nguyên. Con bọ rùa không cần một tờ phim riêng. Mọi đường viền mang số lớn hơn đều ôm lấy bọ rùa, mọi đường viền mang số nhỏ hơn đều để bọ rùa ở ngoài, và giữa hai loại ấy chỉ còn chỗ cho đúng một số. Số đó là **sắc độ** $f(x)$ của chỗ $x$.

![Hình 5. Mỗi câu trả lời giữ lại một nửa đoạn. Số 1/3 ở lại trong mọi đoạn.](figs/05-vi.svg)

Trên đảo đen, đường viền nào cũng ôm mọi chỗ, xuống đến những số nhỏ nhất, nên sắc độ là $0$. Còn trên đất trắng thì chỗ nào cũng nằm ngoài mọi đường viền, nên sắc độ là $1$.

## Không còn chỗ gợn nào

Giờ đến lượt ngón tay. Ngón tay đặt cạnh con bọ rùa, và khách cho phép sắc độ đổi $\frac18$. Ta cần một vùng nhỏ quanh bọ rùa mà trong đó sắc độ không đổi quá chừng ấy. Bọ rùa ở trong $U_{3/8}$, mà tập này mở, nên ở phía ấy có một vùng nhỏ. Giờ xét phía kia. Con vật ở ngoài $U_{5/16}$, còn $U_{1/4}$, kể cả mép, nằm trong $U_{5/16}$. Vậy nó cũng không đậu trên mép ấy, tức là nó ở ngoài tập đóng $\overline{U_{1/4}}$. Phần nằm ngoài một tập đóng là mở, nên ở phía này cũng có một vùng nhỏ. Trong phần chung của hai vùng, chỗ nào cũng ở bên trong đường viền $\frac38$ và bên ngoài đường viền $\frac14$. Vậy mọi sắc độ ở đó đều từ $\frac14$ đến $\frac38$, hơn kém nhau nhiều nhất $\frac18$.

![Hình 6. Con bọ rùa có chỗ trống giữa hai đường viền 1/4 và 3/8. Mọi sắc độ trong vòng tròn nhỏ đều từ 1/4 đến 3/8.](figs/06-vi.svg)

Nếu khách chỉ cho phép $\frac1{1000}$ thì lấy hai đường viền ở một lượt sau, và cách nói vẫn thế. Vậy bức tranh **liên tục**: quanh mỗi chỗ đều có một vùng nhỏ đáp ứng được đòi hỏi, dù đòi hỏi khắt khe đến đâu. Mà chẳng ai phải đo gì cả.

Điều quyết định ở đây chính là luật về mép. Thử tưởng tượng có người lười, vẽ mấy đường viền chồng lên nhau, để $\frac14$, $\frac12$ và $\frac34$ dùng chung một đoạn nét. Các tập vẫn nằm trong nhau đấy. Nhưng ngón tay nào băng qua đoạn chung ấy sẽ nhảy từ một sắc độ nhiều nhất là $\frac14$ lên một sắc độ ít nhất là $\frac34$.

![Hình 7. Ba đường viền dùng chung một đoạn nét. Đi theo mũi tên, đến đó sắc độ nhảy vọt.](figs/07-vi.svg)

## Một thế giới không có màu xám ở giữa

Thế thì có phải lúc nào cũng còn chỗ không? Giáo sư Abel lấy trong túi ra ba ngôi nhà nhỏ, nhà Ann, nhà Ben và nhà Cora, rồi viết ra tất cả các tập mở của con phố. Một không gian chỉ cần một danh sách như thế là đủ.

| Tập mở | Ann | Ben | Cora |
|---|---|---|---|
| không nhà nào | không | không | không |
| {Ben} | không | có | không |
| {Ann, Ben} | có | có | không |
| {Ben, Cora} | không | có | có |
| cả ba nhà | có | có | có |

Một tập là đóng nếu phần nằm ngoài tập ấy là mở. Tập {Ben} không đóng, vì {Ann, Cora} không có trong danh sách, nên chỉ riêng điều ấy con phố đã không chuẩn tắc. Nửa sau của lời hứa cũng hỏng. {Ann} đóng, vì {Ben, Cora} có trong danh sách, và {Cora} cũng đóng vì lẽ tương tự. Hai tập ấy không có điểm chung. Nhưng tập mở nào chứa Ann cũng chứa Ben, và tập mở nào chứa Cora cũng thế. Bây giờ thử tô nhà Ann màu đen, nhà Cora màu trắng. Trong vùng nào quanh Ann cũng có Ben. Đòi sai lệch nhỏ đến đâu Ben cũng phải theo, nên Ben và Ann phải cùng một sắc độ. Cũng vì lẽ ấy, Ben có cùng sắc độ với Cora. Trên con phố này, bức tranh nào không có chỗ gợn thì chỉ có một màu.

![Hình 8. Các tập mở khác rỗng của con phố. Tập nào cũng chứa Ben.](figs/08-vi.svg)

Vậy không thể bỏ lời hứa của không gian chuẩn tắc, mà đòi như vậy cũng không phải là đòi quá. Nếu có một bức tranh không gợn, bằng $0$ trên $A$ và bằng $1$ trên $B$, thì những chỗ có sắc độ nhỏ hơn $\frac12$ và những chỗ có sắc độ lớn hơn $\frac12$ là hai tập mở không có điểm chung, một tập bao quanh $A$, một tập bao quanh $B$. Đường viền cho ra bức tranh, và bức tranh trả lại đường viền.

Đó là **bổ đề Urysohn**. Bổ đề là một kết quả giúp việc, dùng trên đường đi tới một điều khác, nhưng bổ đề này làm ra những con số trong một thế giới vốn không có số nào. Những bức tranh tiếp theo của bác Victor đều bắt đầu từ đó. Đường viền cũng không nhất thiết phải giống nét bác vẽ. Alice vẽ những đường cong khác và được một vùng biển khác, cũng mượt không kém.

## Con đường đã đi

![Hình 9. Con đường từ một đường viền đến một bức tranh.](figs/09-vi.svg)

::: {.verse}
**Bọ rùa một phần ba**

| Xa gần chẳng hỏi làm chi,
| Trong, ngoài cứ hỏi rồi ghi rõ ràng.
| Từng tờ chồng lớp thẳng hàng,
| Bọ rùa đậu chốn chẳng mang số nào.
| Tờ ôm, tờ bỏ, ghép vào,
| Một phần ba hiện, tài sao là tài!
:::

Trời gần tối, giáo sư Abel đặt chìa khóa lên bàn. Chẳng ai cầm. Bác Victor đang nhìn vào góc nhà sau lò sưởi, nơi có một khung tranh lớn úp mặt vào tường. Bác xoay khung tranh lại, có vẻ không vui lắm. Đó là một bức tranh núi. Thung lũng đã vẽ xong, tuyết trên đỉnh đã vẽ xong, còn ở giữa thì trống trơn. Với mấy tấm bản đồ, bác chỉ cần đen và trắng. Ở đây, những phần đã xong lại có đủ mọi sắc độ. Một bức tranh người ta đã vẽ dở thì có vẽ tiếp cho trọn được không?

## Bí mật toán học

> **Bổ đề Urysohn.** Cho $X$ là một không gian chuẩn tắc, cho $A$ và $B$ là hai tập đóng trong $X$ không có điểm chung. Khi đó có một hàm liên tục $f:X\to[0,1]$ với $f(x)=0$ với mọi $x$ thuộc $A$ và $f(x)=1$ với mọi $x$ thuộc $B$.
>
> Chứng minh gán cho mỗi số $r=\frac k{2^n}$ với $0<r\le1$ một tập mở $U_r$, sao cho $A\subseteq U_r$, $U_1$ là phần nằm ngoài $B$, và $\overline{U_r}\subseteq U_s$ khi $r<s$. Sau đó đặt
>
> $$f(x)=\inf\{r:x\in U_r\},$$
>
> và $f(x)=1$ nếu $x$ không thuộc tập nào trong số đó.

Cách đọc các ký hiệu. $f:X\to[0,1]$ nói rằng $f$ gán cho mỗi điểm của $X$ một số từ $0$ đến $1$. Dấu $\in$ nghĩa là "là một điểm của". Trong $\frac k{2^n}$, số $n$ là số thứ tự của lượt, còn $k$ là một số nguyên từ $1$ đến $2^n$. Dấu ngoặc nhọn gom tất cả những số $r$ mà đường viền tương ứng ôm lấy $x$, và $\inf$ là số lớn nhất không vượt quá số nào trong đó. Với con bọ rùa, đó là $\frac13$. Ở đây, nói đến không gian chuẩn tắc là đã kể cả điều kiện mỗi điểm là một tập đóng. Bổ đề không nói rằng $f$ chỉ bằng $0$ trên $A$. Phần màu đen có thể nhiều hơn phần được đặt. Có một chỗ trong chứng minh lướt qua khá nhanh: lời hứa nói rằng có một đường viền mới, mà không nói là đường nào, nên ở mỗi lượt phải chọn, và có vô hạn lượt.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian chuẩn tắc | Còn chỗ cho một đường viền nữa | Bước $F\subseteq V\subseteq\overline V\subseteq W$ |
| Chia đôi rồi lại chia đôi | Một đường tạo ra hai khe | Mỗi số $\frac k{2^n}$ có một đường viền |
| $\overline{U_r}\subseteq U_s$ khi $r<s$ | Không có hai đường viền nào chung nét | Sắc độ không nhảy |
| $f(x)=\inf\{r:x\in U_r\}$ | Con bọ rùa không có tờ phim riêng | Mỗi chỗ có một sắc độ |
| Ba ngôi nhà | Ben có mặt trong mọi tập mở khác rỗng | Không chuẩn tắc thì có khi chỉ còn một màu |

## Thử nghĩ xem

1. Không gian là đoạn từ $0$ đến $3$. Phần đen là từ $0$ đến $1$, phần trắng là từ $2$ đến $3$. Với mỗi số $r$ ghi trên phim, $U_r$ là tập tất cả các $x$ trong đoạn ấy thỏa mãn $x<\frac54+\frac{3r}4$. Chỗ $\frac32$ có sắc độ bao nhiêu?
2. Sau mười lượt, chồng phim có bao nhiêu tờ, kể cả $U_1$, và hai số cạnh nhau hơn kém bao nhiêu?
3. Trên một đường thẳng, có người vẽ mọi đường viền mang số nhỏ hơn $1$ ở cùng một chỗ: $U_r$ là tập tất cả các $x<1$. Chỉ riêng $U_1$ lớn hơn, là tập tất cả các $x<2$. Bức tranh nào hiện ra, và luật nào đã bị phạm?

::: {.answers}
**Lời giải.**

1. Chỗ $\frac32$ thuộc $U_r$ khi $\frac32<\frac54+\frac{3r}4$, tức là khi và chỉ khi $r>\frac13$. Sắc độ là $\frac13$, đúng sắc độ của con bọ rùa.
2. Có $2^{10}=1024$ tờ, và hai số cạnh nhau hơn kém $\frac1{1024}$.
3. Mọi chỗ bên trái $1$ có sắc độ $0$, mọi chỗ từ $1$ trở đi có sắc độ $1$, nên có chỗ gợn ở $1$. Bao đóng của $U_{1/4}$ chứa chỗ $1$, còn $U_{1/2}$ thì không. Vậy luật $\overline{U_r}\subseteq U_s$ đã bị phạm.
:::

## Ghi chú lịch sử

**Ba năm làm tô pô.** Pavel Urysohn sinh ở Odessa năm 1898. Mùa hè năm 1921, ông bắt tay vào những bài toán tô pô mà Egorov, một giáo sư ở Moskva, giao cho. Năm 1924, ông cùng người bạn Pavel Aleksandrov đi thăm Hilbert, Hausdorff và Brouwer, rồi hai người thuê một ngôi nhà nhỏ bên bờ biển Brittany. Ngày 17 tháng 8, họ ra bơi khi biển động, và Urysohn chết đuối. Ông mới hai mươi sáu tuổi, và chỉ có ba năm làm tô pô. Brouwer và Aleksandrov trông nom những bản thảo ông để lại. Bổ đề với những đường viền mang tên ông.

*Nguồn: J J O'Connor và E F Robertson, Pavel Samuilovich Urysohn, MacTutor History of Mathematics Archive, Đại học St Andrews, mathshistory.st-andrews.ac.uk.*
