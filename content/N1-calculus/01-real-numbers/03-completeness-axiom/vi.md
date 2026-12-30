---
title: Vạch đầu tiên không quá nhỏ
form: 2
quote: "Đồ thất lạc trên đò: một chiếc tất. Lại một chiếc tất. Lại một chiếc tất nữa."
by: "Bảng đồ thất lạc ở bến đầu tiên"
---

Bà Fenoth, người lái đò, chưa để lạc hành khách nào, nhưng tất thì lạc nhiều lắm. Nói cho đúng thì khách làm rơi chứ không phải bà, mà lần nào cũng chỉ rơi một chiếc. Bao nhiêu năm rồi, chưa ai quay lại tìm. Giỏ đã đầy, nhà đò đã có mùi, nên đến ngày giặt giũ, bà đem cả đống tất ra kẹp lên sợi dây đò, mỗi vạch một chiếc. Mỗi phân số trên dây có một vạch, nên không lo thiếu chỗ.

Tính bà ngăn nắp, nên bà xếp theo màu. Vạch trước cổng thì treo tất đỏ, vạch sau cổng thì treo tất xanh. Vạch $q$ ở trước cổng nếu bình phương của nó bé hơn $2$, và ở sau cổng nếu bình phương lớn hơn $2$. Riêng ở cổng không có chiếc tất nào, vì không phân số nào có bình phương bằng $2$, nên ở đó không có vạch để mà kẹp.

Oliver đến đây chính là để chữa chỗ ấy. Cậu cầm trong tay tờ đơn đặt hàng của xưởng bện dây. Đơn ghi: "Đặt thêm một vạch, tại vị trí", rồi đến một ô nhỏ, vừa đủ viết một phân số. Oliver viết $7/5$ rồi gạch đi. Cậu viết $41/29$ rồi lại gạch đi. Làm sao đặt được một vạch ở một chỗ không có tên?

## Chỗ mà không ai vượt qua

Alice nhìn dọc sợi dây, nơi tất đỏ tất xanh đang bay phần phật, rồi bảo rằng có khi không cần gọi tên. Cứ tả chỗ ấy là được. Đám tất đỏ phải có chỗ hết, dù ở đúng chỗ ấy không treo chiếc nào.

Cô bé thử với một sợi dây phơi ngắn trước, để nhìn cho rõ ý trước khi gió làm rối. Trên dây ấy có tất ở $0$, $1/2$, $2/3$, $3/4$, $4/5$ và tiếp nữa: với mỗi số nguyên $n$ từ $1$ trở đi, có một chiếc ở $1-\frac1n$.

![Hình 1. Sợi dây ngắn. Tất treo ở 0, 1/2, 2/3, 3/4 và tiếp nữa, không chiếc nào vượt qua 1.](figs/01-vi.svg)

Bạn đứng ở $2$ thì không chiếc tất nào ở xa hơn bạn. Đứng ở $1{,}5$ cũng vậy. Một chỗ mà không phần tử nào của tập hợp vượt qua được gọi là một **cận trên** của tập hợp ấy. Làm cận trên không khó. Số một trăm là cận trên, mặt trăng cũng là cận trên, miễn là trăng mọc đúng phía. Cái khó là vừa làm cận trên vừa đứng thật gần. Trong tất cả những chỗ ấy, chỗ nào bé nhất?

"Là chiếc tất cuối cùng," Oliver nói ngay. Với tất trong ngăn kéo thì cậu đúng. Nếu tập hợp là $3,-1,7,2$ thì không ai vượt qua $7$, và $7$ cũng là một phần tử. Nhưng sợi dây ngắn không có chiếc tất cuối cùng. Sau $3/4$ có $4/5$, sau mỗi chiếc lại có chiếc kế tiếp, xa hơn một chút. Oliver nắm vào chiếc nào thì cũng đã có chiếc khác vượt qua chiếc ấy.

Vậy chỗ bé nhất mà không ai vượt qua lại không có tất. Chỗ đó là $1$. Alice thấy chắc chắn, còn Oliver thì muốn xem tận mắt.

## Đánh cuộc về một bước lùi

"Từ số $1$, cậu cứ lùi một bước," Alice nói, "bé đến đâu cũng được, tớ sẽ chỉ cho cậu một chiếc tất đã vượt qua cậu."

| Oliver lùi | Cậu đứng ở | Alice chỉ chiếc tất ở |
|---:|---:|---:|
| 0,3 | 0,7 | 3/4 = 0,75 |
| 0,1 | 0,9 | 10/11, khoảng 0,909 |
| 0,001 | 0,999 | 1001/1002, khoảng 0,999002 |

Cô có cách cả. Chiếc tất thứ $n$ treo trước số $1$ đúng $\frac1n$. Oliver lùi $0{,}001$ thì cô chỉ cần một số $n$ có $\frac1n<0{,}001$, và mọi $n$ lớn hơn $1000$ đều dùng được. Cậu lùi một bước bé thế nào thì cũng có một $n$ đủ lớn.

![Hình 2. Lùi một bước từ số 1. Oliver đứng ở 0,7, và mọi chiếc tất từ 3/4 trở đi đều ở xa hơn cậu.](figs/02-vi.svg)

Cuộc chơi này có thứ tự, và cốt lõi nằm ở thứ tự ấy: bước lùi trước, chiếc tất sau. Oliver đang thua nên đề nghị đổi. Alice phải chỉ chiếc tất trước, rồi cậu mới lùi. Cô chỉ $10/11$. Cậu lùi $0{,}05$, đứng ở $0{,}95$, quay lại nhìn, và chiếc tất ấy nằm phía sau cậu. Chơi kiểu này lần nào cậu cũng thắng. Theo thứ tự mới, Alice chỉ thắng được nếu có một chiếc tất treo ở đúng số $1$, mà chiếc ấy thì không có. Đó là một câu hỏi khác: tập hợp có phần tử lớn nhất hay không.

Bây giờ có thể đặt tên được rồi. **Cận trên đúng** của một tập hợp, còn gọi là **supremum**, là chỗ $s$ có hai tính chất:

1. Không phần tử nào của tập hợp vượt qua $s$.
2. Từ $s$ lùi lại một bước, dù bé đến đâu, cũng có phần tử vượt qua ta.

Tính chất thứ nhất nói rằng $s$ đã đủ xa. Tính chất thứ hai nói rằng $s$ không xa quá dù chỉ một sợi tóc. Bước lùi bé xíu thường được gọi là $\varepsilon$, một chữ cái Hy Lạp, đọc là "ép-xi-lon". Vậy tính chất thứ hai nói: với mỗi $\varepsilon>0$ có một phần tử lớn hơn $s-\varepsilon$.

Một tập hợp có thể có hai chỗ như thế không? Giả sử có hai chỗ, chỗ này đứng trước chỗ kia. Từ chỗ xa, ta lùi về chỗ gần. Theo tính chất thứ hai, ở đó đã có một chiếc tất vượt qua ta. Nhưng chỗ gần cũng là chỗ mà không chiếc tất nào vượt qua. Vậy không bao giờ có hơn một cận trên đúng, và ta viết nó là $\sup$. Sợi dây ngắn có cận trên đúng là $1$, và ở đó chẳng có ai. Nếu có một phần tử đứng đúng ở cận trên đúng thì đó là phần tử lớn nhất, gọi là **giá trị lớn nhất**, viết tắt là $\max$.

![Hình 3. Bốn tập hợp và đầu trên của chúng. Chỉ tập hợp thứ nhất có phần tử lớn nhất.](figs/03-vi.svg)

| Tập hợp | Các cận trên | Cận trên đúng | Giá trị lớn nhất |
|---|---|---|---|
| $3;\ -1;\ 7;\ 2$ | $7$ và mọi số lớn hơn | $7$ | $7$ |
| $0;\ 1/2;\ 2/3;\ 3/4$ và tiếp nữa | $1$ và mọi số lớn hơn | $1$ | không có |
| $1;\ 2;\ 3$ và tiếp nữa | không có | không có | không có |
| Tập rỗng | số nào cũng được | không có | không có |

Dòng cuối làm Oliver bật cười. Nếu chẳng có chiếc tất nào thì bạn đứng đâu cũng không ai vượt qua bạn. Vậy chỗ nào cũng là cận trên, bạn lùi mãi vẫn được, và không có chỗ nào bé nhất. Dây phơi trống thì phơi đến đâu cho hết.

## Cái ô trên tờ đơn

Rồi hai bạn quay lại sợi dây dài. Đám đỏ gồm mọi vạch $q$ lớn hơn $0$ có $q^2<2$. Có tất đỏ thật, chẳng hạn chiếc ở $1$. Và không chiếc đỏ nào vượt qua $2$, vì số lớn hơn $2$ thì bình phương lớn hơn $4$. Vậy đám đỏ có cận trên. Cận trên bé nhất nằm ở đâu?

![Hình 4. Tất đỏ và tất xanh ở gần cổng. Phân số nào không bị chiếc đỏ nào vượt qua thì cũng thay được bằng một phân số bé hơn như thế.](figs/04-vi.svg)

Không nằm ở phân số nào cả. Không thể là một vạch đỏ, vì không có chiếc đỏ cuối cùng, nên luôn có chiếc đỏ khác đã vượt qua vạch ấy. Vậy thử các vạch xanh. Không chiếc đỏ nào vượt qua $3/2$. Nhưng $10/7$ bé hơn, mà cũng không chiếc đỏ nào vượt qua, và sau đó lại đến $17/12$. Với mỗi vạch xanh đều có một vạch xanh gần cổng hơn. Trên sợi dây toàn phân số, đám đỏ có vô khối cận trên mà không có cận trên bé nhất. Cái lỗ trên dây chính là như thế, không hơn không kém.

Nhờ vậy Oliver biết phải viết gì vào ô. Cậu viết chữ thật nhỏ, dòng chữ vòng qua góc rồi chạy ngược lên mép giấy:

"Tại chỗ đầu tiên mà không chiếc tất đỏ nào vượt qua."

Cậu sắp dán phong bì thì Alice hỏi còn các bến khác dưới xuôi thì sao. Hẳn còn những bến không có vạch, mà chẳng ai biết là bao nhiêu. Mỗi bến lại gửi một tờ đơn chăng? Oliver lật tờ giấy lại, nghĩ đến ngần ấy phong bì phải liếm, và viết ra mặt sau đơn đặt hàng hay nhất đời mình. Trong lúc đó, ngoài dây phơi có chuyện khác:

::: {.verse}
**Tất lạc đôi**

| Chiếc này thì sờn gót,
| Chiếc kia thủng ngón rồi.
| Hỏi chiếc còn lại đâu,
| Chẳng chiếc nào trả lời.
|
| Bà đem phơi trên dây,
| Mỗi vạch một chiếc thôi.
| Đỏ xếp hàng bên trái,
| Xanh bên phải cùng phơi.
|
| "Chiếc đỏ nào sau cuối?"
| Đi mãi chẳng tìm ra.
| Cứ trỏ vào một chiếc,
| Chiếc khác đã vượt qua.
:::

## Tấm bảng thứ mười hai

Đơn đặt hàng ở mặt sau viết thế này:

"Với mỗi tập hợp vạch không rỗng và có cận trên, xin đặt một vạch tại cận trên đúng của tập hợp ấy."

Giáo sư Abel đọc, bỏ mũ xuống, rồi hỏi mượn bà Fenoth một tấm bảng nhỏ và một cây bút chì. Trên tường nhà đò có mười hai chiếc đinh, và từ thuở nào không ai nhớ, mười một tấm bảng ghi quy tắc cộng, nhân và so sánh đã treo ở đó. Giờ thì chiếc đinh cuối cùng cũng có bảng. Quy tắc mới gọi là **tiên đề về tính đầy đủ**. Tập hợp số nào theo đúng cả mười hai quy tắc thì gọi là tập hợp các **số thực**, ký hiệu là $\mathbb R$.

**Tiên đề** là quy tắc ta đặt ra chứ không chứng minh. Liệu có thể rút nó ra từ mười một quy tắc kia, nếu chịu khó tìm kỹ hơn? Không thể. Các phân số theo đúng mười một quy tắc ấy mà không theo quy tắc này. Vậy nó nói một điều mới.

![Hình 5. Sợi dây trước và sau khi đặt hàng. Chỉ có phân số thì đám đỏ không có vạch kết thúc. Thêm quy tắc thứ mười hai thì có.](figs/05-vi.svg)

Hãy để ý hai điều kiện trong đơn, vì không điều kiện nào viết vào cho lịch sự. Tập rỗng thì không có cận trên đúng, như ta vừa thấy. Tập chạy mãi không dừng như $1,2,3$ và tiếp nữa thì không có cận trên nào, nên cũng chẳng có cận trên bé nhất. Ngoài hai trường hợp ấy, xưởng bện dây bắt buộc phải giao hàng.

Thế còn đầu dưới? Những chiếc tất ở $1,\ 1/2,\ 1/3$ và tiếp nữa cứ xuống gần $0$ mà không tới. Ở đây $0$ là **cận dưới đúng**, còn gọi là **infimum**. Nó không cần một tấm bảng riêng. Bạn chỉ việc sang bờ bên kia mà nhìn sợi dây: trái thành phải, $x$ thành $-x$, và đầu dưới của tập hợp bây giờ là đầu trên.

![Hình 6. Vẫn những chiếc tất ấy, nhìn từ bờ bên này và từ bờ bên kia. Đầu dưới thành đầu trên.](figs/06-vi.svg)

Người chế tạo máy móc rất cần ý này, dù ít khi gọi tên nó ra. Một chiếc cân có thể sai nhiều nhất bao nhiêu, tính trên mọi vật có thể đặt lên cân? Có khi không có vật nào làm cân sai nhiều nhất, vì với mỗi vật lại có một vật khác làm cân sai hơn một chút. Người kỹ sư vẫn có một con số để in lên nhãn: số bé nhất mà không sai số nào vượt qua.

## Con đường đã đi

![Hình 7. Từ một cái ô quá nhỏ đến quy tắc thứ mười hai.](figs/07-vi.svg)

Sợi dây mới tới vào thứ Năm, đóng trong một cái thùng. Nhìn thì chẳng thấy khác gì, và Oliver cằn nhằn mãi, cho đến khi bà Fenoth bảo cậu kéo cần ở chỗ đầu tiên mà không chiếc tất đỏ nào vượt qua. Chiếc răng sắt rơi xuống và cắm chặt. Đến tối gió lặng, và nghe như chính chỗ ấy đang nói:

::: {.verse}
**Lời của một vạch mới**

| Đứng đây chẳng chiếc nào qua,
| Đứng xa hơn nữa cũng là như tôi.
| Nhưng mà lùi một bước thôi,
| Đã nghe có chiếc vượt rồi, cười vang.
| Tôi không cần đứng trong hàng,
| Chẳng cần phải có tất mang bên mình.
| Không còn quá nhỏ, đinh ninh
| Vạch đầu tiên ấy một mình là tôi.
:::

Còn chỗ ấy có đúng là chỗ có bình phương bằng $2$ hay không thì phải kiểm tra, và đó là việc của một ngày khác. Nhưng Alice đang lo chuyện khác. Một sợi dây thêm nhiều vạch mới như vậy, biết đâu lại có những chỗ xa ngoài tầm với. Nếu con mèo đi dọc dây bằng những bước đều nhau, mà bước rất ngắn, thì cuối cùng chú có vượt qua được mọi vạch không? Hay có chỗ xa đến nỗi bao nhiêu bước cũng không đủ?

## Bí mật toán học

> Cho $S$ là một tập hợp số trong một trường có thứ tự.
>
> **Cận trên.** $b$ là một cận trên của $S$ nếu $x\le b$ với mọi $x$ thuộc $S$. Nếu có một số như thế, $S$ **bị chặn trên**.
>
> **Cận trên đúng.** $s=\sup S$ là cận trên bé nhất: nó là một cận trên, và $s\le b$ với mọi cận trên $b$. Nói cách khác: $x\le s$ với mọi $x$ thuộc $S$, và với mỗi $\varepsilon>0$ có một $x$ thuộc $S$ sao cho $x>s-\varepsilon$. Có nhiều nhất một số như vậy.
>
> **Giá trị lớn nhất.** Nếu $\sup S$ thuộc $S$ thì nó là $\max S$.
>
> **Đầu dưới.** Cận dưới đúng $\inf S$ là cận dưới lớn nhất, và $\inf S=-\sup(-S)$, trong đó $-S$ là tập các số $-x$ với $x$ thuộc $S$.
>
> **Tiên đề về tính đầy đủ.** Mọi tập hợp không rỗng và bị chặn trên đều có cận trên đúng. Trường có thứ tự với tính chất này gọi là **đầy đủ**. Tập **số thực** $\mathbb R$ là một trường có thứ tự đầy đủ.
>
> $\mathbb Q$ không đầy đủ: tập các số hữu tỉ $q>0$ với $q^2<2$ không rỗng, bị chặn trên, mà không có cận trên đúng trong $\mathbb Q$.

Cách đọc các ký hiệu: $x\le b$ cho phép $x=b$, nên một cận trên có thể là phần tử của tập hợp. Vì sao hai cách tả số $s$ lại là một? Số nào bé hơn $s$ cũng viết được là $s-\varepsilon$. Nói rằng có một phần tử vượt qua số ấy cũng là nói rằng số ấy không phải cận trên. Vậy "mọi số bé hơn đều hỏng" và "$s$ là số bé nhất không hỏng" là cùng một câu.

Có thể bạn muốn hỏi kiếm đâu ra một trường có thứ tự đầy đủ. Lúc này ta mới đặt hàng chứ chưa ai làm ra, như cái thùng trước hôm thứ Năm. Có thể dựng nó từ các phân số, và chỉ có một mà thôi, nếu không kể cách gọi tên các phần tử.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Cận trên | Chỗ không chiếc tất nào vượt qua | Nói rằng một thứ nằm trong giới hạn cho phép |
| Cận trên đúng | Chỗ đầu tiên không quá nhỏ | Có chỗ kết thúc dù không có phần tử cuối |
| Đánh cuộc | Bước lùi trước, chiếc tất sau | Thử xem một cận trên có bé nhất không |
| Tiên đề về tính đầy đủ | Tấm bảng trên chiếc đinh thứ mười hai | Sợi dây không còn lỗ |
| Cận dưới đúng | Vẫn sợi dây ấy, nhìn từ bờ bên kia | Có đầu dưới mà không cần quy tắc mới |

## Thử nghĩ xem

1. Tập các số $x$ với $x<5$ có cận trên đúng và giá trị lớn nhất là gì? Còn cận dưới đúng thì sao?
2. Alice cuộc rằng $2$ là cận trên đúng của sợi dây ngắn $0;\ 1/2;\ 2/3$ và tiếp nữa. Tính chất nào trong hai tính chất đúng, và Oliver lùi bao nhiêu thì thắng?
3. Tập $S$ có cận trên đúng là $4$. Cộng $10$ vào mỗi phần tử thì cận trên đúng mới là bao nhiêu? Còn nếu nhân mỗi phần tử với $-1$ thì ta biết được đầu nào?

::: {.answers}
**Lời giải.** 1. Cận trên đúng là $5$. Không có giá trị lớn nhất, vì $5$ không thuộc tập hợp, và với mỗi phần tử đều có phần tử lớn hơn. Không có cận dưới đúng, vì tập hợp không có cận dưới nào. 2. Tính chất thứ nhất đúng: không chiếc tất nào vượt qua $2$. Tính chất thứ hai sai. Oliver lùi $0{,}5$, đứng ở $1{,}5$, và không chiếc tất nào ở xa hơn cậu. 3. Cận trên đúng mới là $14$. Sau khi nhân, ta biết đầu dưới: cận dưới đúng là $-4$.
:::

## Ghi chú lịch sử

**Một đầu mút cần được chứng minh.** Năm 1817, Bernard Bolzano, linh mục và giáo sư ở Praha, in một bài viết mà tên dịch ra là "Chứng minh thuần túy giải tích". Ông muốn giải tích không phải dựa vào những đại lượng gọi là bé vô cùng, và trong bài ấy ông chỉ ra rằng một dãy bị chặn thuộc một loại nhất định thì có cận trên đúng. Phải hơn năm mươi năm sau mới có người công bố cách dựng các số thực. Bài viết không làm ông nổi tiếng. Tháng 12 năm 1819, do sức ép của chính quyền, ông bị đình chỉ chức vụ, bị quản thúc tại nhà và không được in sách. Mãi sau khi ông mất, ý tưởng của ông mới được nhiều người biết đến. Ông đã tìm ra chỗ mà không ai vượt qua, và suốt một thời gian dài không ai để ý rằng ông đang đứng ở đó.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Bernard Placidus Johann Nepomuk Bolzano" và "The real numbers: Stevin to Hilbert", MacTutor History of Mathematics Archive.*
